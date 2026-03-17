import discord
from discord import app_commands
from discord.ext import commands
import os

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class StatusView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="⭕ 対応可能", style=discord.ButtonStyle.success)
    async def ok(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(content="⭕ 対応可能", view=self)

    @discord.ui.button(label="🔺 少し遅れる", style=discord.ButtonStyle.primary)
    async def maybe(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(content="🔺 少し遅れる", view=self)

    @discord.ui.button(label="❌ 対応不可", style=discord.ButtonStyle.danger)
    async def no(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(content="❌ 対応不可", view=self)

@bot.event
async def on_ready():
    # 1480526005063127155
    guild = discord.Object(id=YOUR_SERVER_ID)
    bot.tree.copy_global_to(guild=guild)
    await bot.tree.sync(guild=guild)
    print(f"ログイン成功: {bot.user}")

@bot.tree.command(name="status", description="対応状況を表示")
async def status(interaction: discord.Interaction):
    await interaction.response.send_message("対応状況を選んで👇", view=StatusView())

bot.run(os.getenv("DISCORD_TOKEN"))
