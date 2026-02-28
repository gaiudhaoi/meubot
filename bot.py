import disy")
CARGO_ID = canning found a Discord Bot Token secret on line   # troca pelo ID do cargo

intents = discord.Intents.all()

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")

class BotaoCargo(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Pegar Cargo", style=discord.ButtonStyle.green)
    async def pegar_cargo(self, interaction: discord.Interaction, button: discord.ui.Button):
        cargo = interaction.guild.get_role(CARGO_ID)
        if cargo:
            await interaction.user.add_roles(cargo)
            await interaction.response.send_message("Cargo adicionado 😈", ephemeral=True)

@bot.command()
async def painel(ctx):
    await ctx.send("Clique no botão:", view=BotaoCargo())

bot.run(TOKEN)n
