from gpt4all import GPT4All
from bs4 import BeautifulSoup


def ask_ai(html, target_text):
    soup = BeautifulSoup(html, "html.parser")


    tag_list = [
        'input', 'button', 'a', 'select', 'textarea',
        'form', 'label', 'fieldset', 'legend',
        'details', 'summary', 'dialog',
        'table', 'thead', 'tbody', 'tr', 'td', 'th',
        'ul', 'ol', 'li'
    ]

    relevant_elements = soup.find_all(tag_list)

    relevant_elements += soup.find_all(attrs={"role": True})

    relevant_elements += soup.find_all(attrs={"onclick": True})

    relevant_elements = list({id(el): el for el in relevant_elements}.values())


    def summarize_element(el):
        """
        Produces a compact, consistent element summary for the LLM.
        """
        attrs = {}

        for attr in ["id", "class", "name", "type", "role", "onclick"]:
            if el.get(attr):
                val = el.get(attr)
                if isinstance(val, list):
                    val = ".".join(val[:3])
                attrs[attr] = str(val)[:40]

        for k, v in el.attrs.items():
            if k.startswith("data-"):
                attrs[k] = str(v)[:40]

        text = el.get_text(strip=True)
        if text:
            attrs["text"] = text[:40]

        if el.get("placeholder"):
            attrs["placeholder"] = el.get("placeholder")[:40]

        attr_str = ", ".join(f'{k}="{v}"' for k, v in attrs.items())
        return f"<{el.name} {attr_str}>"

    def priority(el):
        clickable = (
            el.name in ["button", "a", "input"] or
            el.get("onclick") or
            (el.get("role") in ["button", "link"])
        )
        return 0 if clickable else 1

    relevant_elements.sort(key=priority)

    elements_summary = [summarize_element(el) for el in relevant_elements[:12]]


    elements_str = "\n".join(elements_summary)

    prompt = f"""
         You are given a list of parsed HTML elements:

                {elements_str}

                  Your task:
                  - Identify the element whose visible text or label best matches: "{target_text}".
                  - Produce the most stable CSS selector possible.
                   -Prefer:
                     * id
                     * data-* attributes
                     * name
                     * type
                     * role
                 - If no unique attribute exists, use tag + class + nth-of-type.
                 - Return ONLY the CSS selector string with no explanation.
                      """

    try:
        model = GPT4All("Meta-Llama-3-8B-Instruct.Q4_0.gguf")
        with model.chat_session():
            response = model.generate(prompt, max_tokens=1024)
        selector = response.strip()
        if "ERROR" in selector or "cannot be processed" in selector:
            raise ValueError("AI returned error")
        return selector
    except Exception as e:
        print(f"AI selector generation failed: {e}. Using fallback selector.")
        if "email" in target_text.lower() or "phone" in target_text.lower():
            return 'input[type="email"], input[name*="email"], input[id*="email"]'
        elif "password" in target_text.lower():
            return 'input[type="password"]'
        elif "login" in target_text.lower() and "button" in target_text.lower():
            return 'button[type="submit"], input[type="submit"], button:contains("Sign in"), button:contains("Log in")'
        else:
            return 'input'
