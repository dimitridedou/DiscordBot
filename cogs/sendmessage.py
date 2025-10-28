import discord
from discord.ext import commands
from discord import app_commands

# 🔑 Custom check για πολλαπλούς ρόλους
def has_any_role(*role_ids):
    async def predicate(interaction: discord.Interaction) -> bool:
        return any(role.id in role_ids for role in interaction.user.roles)
    return app_commands.check(predicate)


# ✅ Modal για αποστολή μηνύματος
class ChannelMessageModal(discord.ui.Modal):
    def __init__(self, channel: discord.abc.Messageable):
        super().__init__(title=f"Αποστολή σε: {getattr(channel, 'name', 'Thread')[:30]}")
        self.channel = channel
        self.message_input = discord.ui.TextInput(
            label="Μήνυμα",
            style=discord.TextStyle.paragraph,
            placeholder="Γράψε το μήνυμά σου εδώ"
        )
        self.add_item(self.message_input)

    async def on_submit(self, interaction: discord.Interaction):
        try:
            await self.channel.send(self.message_input.value)
            await interaction.response.send_message("✅ Το μήνυμα στάλθηκε επιτυχώς.", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"⚠️ Σφάλμα: {e}", ephemeral=True)


# 🔍 Το βασικό Cog
class SendMessage(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="sendmessage", description="Στείλε μήνυμα στο ίδιο κανάλι ή thread (μόνο για Admins)")
    @has_any_role(ID_HERE_ROLE)  # βάζεις εδώ το σωστό role ID
    async def sendmessage(self, interaction: discord.Interaction):

        # ✅ Βεβαιώσου ότι είναι text κανάλι ή thread
        if not isinstance(interaction.channel, (discord.TextChannel, discord.Thread)):
            await interaction.response.send_message(
                "❌ Η εντολή μπορεί να χρησιμοποιηθεί μόνο σε text κανάλια ή forum threads.",
                ephemeral=True
            )
            return

        # ✅ Άνοιγμα modal για εισαγωγή μηνύματος
        await interaction.response.send_modal(ChannelMessageModal(interaction.channel))


# 🔧 Setup function για να φορτωθεί το Cog
async def setup(bot: commands.Bot):
    await bot.add_cog(SendMessage(bot))



# 🔄 Sync commands όταν μπαίνει online το bot
@commands.Cog.listener()
async def on_ready():
    await self.bot.tree.sync()
