import discord
from discord.ext import commands
from discord import app_commands

# 🔑 Custom check για πολλαπλούς ρόλους
def has_any_role(*role_ids):
    async def predicate(interaction: discord.Interaction) -> bool:
        return any(role.id in role_ids for role in interaction.user.roles)
    return app_commands.check(predicate)


GUILD_ID = ID_HERE  # Βάλε εδώ το ID του server σου


class UpdateServerInsights(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

        # Μόνο το κανάλι για τα Μέλη
        self.voice_channel_meli = ID_Channel_channel_meli # Βάλε εδώ το ID του καναλιού φωνής για τα Μέλη

        # IDs ρόλων
        self.role_developer = ID_ROLE_developer # Βάλε εδώ το ID του ρόλου Developer
        self.role_network = ID_ROLE_network # Βάλε εδώ το ID του ρόλου Network
        self.role_cyber = ID_ROLE_cyber # Βάλε εδώ το ID του ρόλου Cybersecurity
        self.role_web_dev = ID_ROLE_web_dev # Βάλε εδώ το ID του ρόλου Web Developer
        self.role_hardware = ID_ROLE_hardware # Βάλε εδώ το ID του ρόλου Hardware

        # Ρόλοι που μπορούν να τρέξουν την εντολή
        self.allowed_roles = [_ID_ROLE_HERE]  # μπορείς να προσθέσεις κι άλλους

    @commands.Cog.listener()
    async def on_ready(self):
        # Guild-specific sync για άμεση εμφάνιση
        guild = discord.Object(id=GUILD_ID)
        await self.bot.tree.sync(guild=guild)
        print("✅ Guild commands synced")

    # 🎯 Command με custom check
    @app_commands.command(name="updateserverinsights", description="Update server insights")
    @has_any_role(*[1199379961295945829])  # μπορείς να βάλεις όλα τα allowed_roles εδώ
    async def rename(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)

        messages = []

        # Κανάλι μόνο για το σύνολο των μελών
        channel = self.bot.get_channel(self.voice_channel_meli)
        if isinstance(channel, discord.VoiceChannel):
            members = [m for m in interaction.guild.members if not m.bot]
            channel_name = f"🙍‍♂️ ┆ {len(members)} Μέλη"
            await channel.edit(name=channel_name)
            messages.append(f"Έχουμε {len(members)} Μέλη")
        else:
            messages.append("Το κανάλι Μέλη δεν είναι φωνής.")

        # Μετρήσεις για ρόλους χωρίς αλλαγή ονόματος καναλιού
        role_data = [
            (self.role_developer, "Developers"),
            (self.role_network, "Network"),
            (self.role_cyber, "Cybersecurity"),
            (self.role_web_dev, "Web Developer"),
            (self.role_hardware, "Hardware"),
        ]

        for role_id, label in role_data:
            role = discord.utils.get(interaction.guild.roles, id=role_id)
            members = [m for m in interaction.guild.members if not m.bot and role in m.roles]
            messages.append(f"Έχουμε {len(members)} {label}")

        # Μέλη χωρίς ρόλους
        members_with_no_roles = [m for m in interaction.guild.members if not m.bot and len(m.roles) == 1]
        messages.append(f"Χωρίς κανέναν ρόλο: {len(members_with_no_roles)} μέλη")

        await interaction.followup.send("\n".join(messages), ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(UpdateServerInsights(bot))
