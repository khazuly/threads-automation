from khazai import Client

from config import AI_MODEL, LINK_PRODUK, SYSTEM_PROMPT


class AICommenter:
    def __init__(self):
        prompt = SYSTEM_PROMPT.format(link=LINK_PRODUK)
        self.ai = Client(system=prompt, model=AI_MODEL)

    def generate(self, caption, username):
        if not caption:
            caption = "(no caption)"

        prompt = (
            f"Buat komentar buat postingan Threads ini:\n"
            f"Username: @{username}\n"
            f"Caption: \"{caption}\"\n\n"
            f"Balas dengan komentar santai bahasa sehari-hari (ga baku). "
            f"Sisipkan link {LINK_PRODUK} secara natural."
        )

        reply = self.ai(prompt=prompt, memory=False)
        return reply.strip()
