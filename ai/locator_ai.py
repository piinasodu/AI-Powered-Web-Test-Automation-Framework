from gpt4all import GPT4All
from bs4 import BeautifulSoup

def ask_ai(html, target_text):
    # Preprocess HTML to extract relevant elements and reduce token count
    soup = BeautifulSoup(html, "html.parser")
    relevant_elements = soup.find_all(['input', 'button', 'a', 'select', 'textarea'])

    # Build a concise summary of relevant elements with key attributes, limit to 10 elements
    elements_summary = []
    for elem in relevant_elements[:10]:  # Limit to first 10 elements
        attrs = {}
        if elem.get('id'):
            attrs['id'] = elem.get('id')
        if elem.get('class'):
            attrs['class'] = ' '.join(elem.get('class')[:2])  # Limit classes
        if elem.get('name'):
            attrs['name'] = elem.get('name')
        if elem.get('type'):
            attrs['type'] = elem.get('type')
        if elem.get('placeholder'):
            attrs['placeholder'] = elem.get('placeholder')[:20]  # Limit placeholder
        text = elem.get_text(strip=True)[:20]  # Limit text to 20 chars
        elements_summary.append(f"{elem.name} {attrs} '{text}'")

    # Create a prompt with the summary as a string
    elements_str = '; '.join(elements_summary)
    prompt = f"""
    HTML elements: {elements_str}
    Suggest CSS selector for '{target_text}'. Return ONLY selector.
    """

    try:
        model = GPT4All("Meta-Llama-3-8B-Instruct.Q4_0.gguf")
        with model.chat_session():
            response = model.generate(prompt, max_tokens=1024)
        selector = response.strip()
        # Basic validation: ensure it's not an error message
        if "ERROR" in selector or "cannot be processed" in selector:
            raise ValueError("AI returned error")
        return selector
    except Exception as e:
        print(f"AI selector generation failed: {e}. Using fallback selector.")
        # Fallback selectors based on target_text
        if "email" in target_text.lower() or "phone" in target_text.lower():
            return 'input[type="email"], input[name*="email"], input[id*="email"]'
        elif "password" in target_text.lower():
            return 'input[type="password"]'
        elif "login" in target_text.lower() and "button" in target_text.lower():
            return 'button[type="submit"], input[type="submit"], button:contains("Sign in"), button:contains("Log in")'
        else:
            return 'input'  # Generic fallback
