# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount

from bedrockagent import ask_agent


class MyBot(ActivityHandler):
    # See https://aka.ms/about-bot-activity-message to learn more about the message and other activity types.

    async def on_message_activity(self, turn_context: TurnContext):
        print(f"Caller ID: {turn_context.activity.caller_id}")
        print(f"Recipient ID: {turn_context.activity.recipient.id}")
        # answer =  ask_agent(turn_context.activity.text,turn_context.activity.recipient.id)
        answer = turn_context.activity.text
        # answer = "Hello! Welcome back. How can I assist you today? Is there any specific information you're looking for or any questions you have about insurance?"
        await turn_context.send_activity(answer)

    async def on_members_added_activity(
        self,
        members_added: ChannelAccount,
        turn_context: TurnContext
    ):
        for member_added in members_added:
            if member_added.id != turn_context.activity.recipient.id:
                await turn_context.send_activity("Hello and welcome!")
