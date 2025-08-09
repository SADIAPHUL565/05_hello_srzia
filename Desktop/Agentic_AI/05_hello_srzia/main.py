import chainlit as cl

@cl.on_message
async def main(message: cl.Message):
    response = f"Go it: {message.content}"
    await cl.Message(content=response).send()

