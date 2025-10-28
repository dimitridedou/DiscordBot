import discord
from discord import app_commands, Interaction
from discord.ext import commands

class DecimalConverter(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="decimal2hex", description="Μετατροπή δεκαδικού αριθμού σε δεκαεξαδικό")
    @app_commands.describe(decimal="Ο δεκαδικός αριθμός (π.χ. 255)")
    async def decimal2hex(self, interaction: Interaction, decimal: int):
        try:
            hex_value = hex(decimal).upper().replace("0X", "0x")
            await interaction.response.send_message(
                f"🔢 Δεκαδικό: `{decimal}` → Δεκαεξαδικό: `{hex_value}`",
                ephemeral=True
            )
        except Exception as e:
            await interaction.response.send_message(
                f"❌ Σφάλμα: {str(e)}",
                ephemeral=True
            )

async def setup(bot):
    await bot.add_cog(DecimalConverter(bot))
