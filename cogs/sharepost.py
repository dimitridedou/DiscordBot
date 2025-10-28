import discord
from discord.ext import commands
from discord import app_commands
import aiohttp

# 🔑 Custom check για πολλαπλούς ρόλους
def has_any_role(*role_ids):
    async def predicate(interaction: discord.Interaction) -> bool:
        return any(role.id in role_ids for role in interaction.user.roles)
    return app_commands.check(predicate)

GUILD_ID = ID_HERE  # ID του server σου

# ✅ Modal που στέλνει μήνυμα μέσω προκαθορισμένου webhook URL
class ChannelMessageModal(discord.ui.Modal):
    def __init__(self, webhook_url: str):
        super().__init__(title="Αποστολή μέσω Webhook")
        self.webhook_url = webhook_url

        self.message_input = discord.ui.TextInput(
            label="Μήνυμα",
            style=discord.TextStyle.paragraph,
            placeholder="Γράψε το μήνυμά σου εδώ"
        )
        self.add_item(self.message_input)

    async def on_submit(self, interaction: discord.Interaction):
        try:
            async with aiohttp.ClientSession() as session:
                payload = {"content": self.message_input.value}
                async with session.post(self.webhook_url, json=payload) as resp:
                    if resp.status == 204:
                        await interaction.response.send_message("✅ Το μήνυμα στάλθηκε.", ephemeral=True)
                    else:
                        await interaction.response.send_message(f"⚠️ Σφάλμα ({resp.status})", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"⚠️ Σφάλμα: {e}", ephemeral=True)

# 🔍 Cog
class SharePost(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

        # 🔗 Προκαθορισμένα Webhook URLs ανά κανάλι (channel_id: webhook_url)
        self.webhooks_live_tiktok = {}
        self.webhooks_tiktok = {}
        self.webhooks_insta = {}
        self.webhooks_yt = {}

        # Ρόλοι που μπορούν να χρησιμοποιούν τα commands
        self.allowed_roles = [ID_HERE_ROLE]  # Μπορείς να προσθέσεις κι άλλους

    @commands.Cog.listener()
    async def on_ready(self):
        # Guild-specific sync για άμεση εμφάνιση
        guild = discord.Object(id=GUILD_ID)
        await self.bot.tree.sync(guild=guild)

    # 🎯 Commands με custom check
    @app_commands.command(name="sharetiktok", description="Νέο video στο TikTok")
    async def postfb(self, interaction: discord.Interaction):
        await self._handle_post(interaction, self.webhooks_tiktok)

    @app_commands.command(name="livetiktok", description="Live TikTok")
    async def livetiktok(self, interaction: discord.Interaction):
        await self._handle_post(interaction, self.webhooks_live_tiktok)

    @app_commands.command(name="sharepostinsta", description="Νέο post στο Instagram")
    async def postinsta(self, interaction: discord.Interaction):
        await self._handle_post(interaction, self.webhooks_insta)

    @app_commands.command(name="sharevideoyt", description="Νέο Video στο YouTube")
    async def newvideoyt(self, interaction: discord.Interaction):
        await self._handle_post(interaction, self.webhooks_yt)

    async def _handle_post(self, interaction: discord.Interaction, webhook_map: dict):
        webhook_url = webhook_map.get(interaction.channel.id)
        if not webhook_url:
            await interaction.response.send_message("❌ Δεν υπάρχει webhook για αυτό το κανάλι.", ephemeral=True)
            return

        await interaction.response.send_modal(ChannelMessageModal(webhook_url))

# 🔧 Setup
async def setup(bot: commands.Bot):
    await bot.add_cog(SharePost(bot))
