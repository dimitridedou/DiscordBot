import discord
from discord import app_commands, Interaction
from discord.ext import commands

class DecimalToBinary(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="decimal2binary",
        description="Μετατροπή δεκαδικού αριθμού σε δυαδικό (8-bit)"
    )
    @app_commands.describe(decimal="Ο δεκαδικός αριθμός (π.χ. -5 έως 255)")
    async def decimal2binary(self, interaction: Interaction, decimal: int):
        try:
            if not (-128 <= decimal <= 255):
                await interaction.response.send_message(
                    "❌ Υποστήριξη μόνο για 8-bit τιμές (-128 έως 255).",
                    ephemeral=True
                )
                return

            # Μετατροπή unsigned (αν είναι θετικός)
            binary_unsigned = bin(decimal & 0xFF)[2:].zfill(8)

            if decimal < 0:
                abs_binary = bin(abs(decimal))[2:].zfill(8)

                # One's complement: flip the bits
                ones_complement = ''.join('1' if b == '0' else '0' for b in abs_binary)

                # Two's complement: προσθέτουμε 1 στο one's
                twos_complement = bin((int(ones_complement, 2) + 1) & 0xFF)[2:].zfill(8)

                message = (
                    f"🔢 Δεκαδικός αριθμός: `{decimal}`\n"
                    f"• 🔹 One's complement (συμπλήρωμα ως προς 1): `{ones_complement}`\n"
                    f"• 🔸 Two's complement (συμπλήρωμα ως προς 2): `{twos_complement}`"
                )

            else:
                message = (
                    f"🔢 Δεκαδικός αριθμός: `{decimal}`\n"
                    f"• 🔸 Δυαδικός (8-bit unsigned): `{binary_unsigned}`"
                )

            await interaction.response.send_message(message, ephemeral=True)

        except Exception as e:
            await interaction.response.send_message(f"❌ Σφάλμα: {str(e)}", ephemeral=True)

async def setup(bot):
    await bot.add_cog(DecimalToBinary(bot))
