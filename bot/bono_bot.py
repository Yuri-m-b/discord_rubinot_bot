"""Main file to run the Bono bot."""

import discord
import parsers

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready() -> None:
    print(f"We have logged in as {client.user}")


@client.event
async def on_message(message) -> None:
    """Handle incoming messages and respond to commands."""

    if message.content.lower() == "bono" or message.content.lower() == "oi bono":
        await message.channel.send(
            f"Olá {message.author.mention}! Eu sou o Bono. O que posso fazer por você?"
        )
        await message.channel.send(
            'Digite "analise" para que eu possa analisar algo para você.'
        )

        # Wait for the user's next message in the same channel.
        try:
            response = await client.wait_for(
                "message",
                timeout=60,
                check=lambda user_message: user_message.author == message.author
                and user_message.channel == message.channel,
            )

            if response.content.lower() == "analise":
                await message.channel.send("Envie os dados da sua hunting session.")

                clipboard_data = await client.wait_for(
                    "message",
                    timeout=60,
                    check=lambda user_message: user_message.author == message.author
                    and user_message.channel == message.channel,
                )
                parsed_data = parsers.parse_hunting_session(clipboard_data.content)
                await message.channel.send(f"Analisando: {parsed_data}")
        except Exception as exception:
            await message.channel.send(f"Tempo esgotado ou erro: {str(exception)}")


client.run((open("../bot_key.txt", encoding="utf-8").read()))
