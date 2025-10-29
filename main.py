import re

text ="""
That is precisely why I appear rather unbothered or "silly" when it comes to certain things. I do not change the restaurants I visit, my fashion sense remains the same, I have retained the same domestic help, and I've been purchasing the exact same pair of shoes for years. That's simply how I am — I suppose you could say I'm programmed that way.

I am not like the men you may commonly find in your social circles — those who enjoy frequent travel, exploring new restaurants, or showing interest in various women. My interests are quite different from what is typically expected of a Pakistani man.

I place little value on grand homes or luxury vehicles. What truly impresses me are individuals who are talented, self‑made, skilled, and possess good manners and etiquette. I would much rather be surrounded by principled and capable people — even if they live modestly — than to own a BMW parked in my driveway. That, to me, is a far greater source of pride and fulfilment."""
lowercase_text = text.lower()





















# Replace commas with "..."
modified_text = lowercase_text.replace(",", "....")
modified_text = modified_text.replace("— ", "..")
modified_text = modified_text.replace("—", " ")
modified_text = modified_text.replace(",", "!")
modified_text = modified_text.replace("'", " ")
modified_text = modified_text.replace("'t", "t")
modified_text = modified_text.replace("'ll", " will")
modified_text = modified_text.replace("—", " ")
# Replace non-breaking hyphen with space (for "self‑made" -> "self made")
modified_text = modified_text.replace("‑", " ")

# modified_text = modified_text.replace(".", " -_- ")

modified_text = modified_text.replace("you", "u")
# Replace "and" only as a whole word (not within words like "grand")
modified_text = re.sub(r'\band\b', 'nd', modified_text)
modified_text = modified_text.replace("would", "wouldd")

coca = modified_text






print(coca)
284141.94
21065.02