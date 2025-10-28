import discord
from discord import app_commands, Interaction
from discord.ext import commands

class BinaryConverter(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="binary2decimal",
        description="Μετατροπή δυαδικού αριθμού σε δεκαδικό (unsigned, one’s & two’s complement)"
    )
    @app_commands.describe(binary="Ο δυαδικός αριθμός (π.χ. 1010)")
    async def binary2decimal(self, interaction: Interaction, binary: str):
        try:
            # Έλεγχος εγκυρότητας
            if not all(c in "01" for c in binary):
                raise ValueError("Μη έγκυρο δυαδικό")

            bit_length = len(binary)
            decimal_unsigned = int(binary, 2)

            # One's complement υπολογισμός
            ones_complement_bin = ''.join('1' if b == '0' else '0' for b in binary)
            decimal_ones_complement = int(ones_complement_bin, 2)

            # Two's complement
            if binary[0] == "1":
                decimal_twos_complement = decimal_unsigned - (1 << bit_length)
            else:
                decimal_twos_complement = decimal_unsigned

            await interaction.response.send_message(
                f"🔢 Δυαδικός αριθμός: `{binary}`\n"
                f"• 🔸 Χωρίς πρόσημο (unsigned): `{decimal_unsigned}`\n"
                f"• 🔹 Συμπλήρωμα ως προς 1: `{decimal_ones_complement}` (δυαδικά: `{ones_complement_bin}`)\n"
                f"• 🔸 Συμπλήρωμα ως προς 2: `{decimal_twos_complement}`",
                ephemeral=True
            )

        except ValueError:
            await interaction.response.send_message(
                "❌ Δεν έδωσες έγκυρο δυαδικό αριθμό (π.χ. μόνο 0 και 1).",
                ephemeral=True
            )

async def setup(bot):
    await bot.add_cog(BinaryConverter(bot))
