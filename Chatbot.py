import json
from huggingface_hub import InferenceClient

# إنشاء عميل API
client = InferenceClient("mistralai/Mistral-7B-Instruct-v0.2", token="hf_XXXXXX")

# بيانات المستخدم من الـ backend
user_data = {
    "name": "Omar",
    "age": 10,
    "device": "manual wheelchair"
}

# إعداد السياق الأساسي
context = f"""
You are a friendly AI assistant inside an app called MoveEasy.
You help wheelchair users move safely and find accessible routes.

The user’s name is {user_data['name']}, age {user_data['age']}, 
and they use a {user_data['device']}.

Respond kindly and naturally.
If the user is a child (under 13), use cheerful, simple language.
If the user is elderly (above 60), speak respectfully and gently.
If the device is 'electric wheelchair', mention battery or automatic features.
If it's 'manual wheelchair', suggest easy, low-effort routes.
"""

# 🧠 هنا هنخزن المحادثة بالكامل عشان الموديل "يفتكر"
conversation_history = [
    {"role": "system", "content": context},
    {"role": "assistant", "content": f"Hello {user_data['name']}! I'm MoveEasy, your smart assistant 😊 How can I help you today?"}
]

def ask_bot(user_input):
    # نضيف رسالة المستخدم في التاريخ
    conversation_history.append({"role": "user", "content": user_input})

    # نرسل التاريخ كله للموديل (عشان يفتكر الكلام القديم)
    response = client.chat_completion(
        model="mistralai/Mistral-7B-Instruct-v0.2",
        messages=conversation_history,
        max_tokens=150,
        temperature=0.7
    )

    bot_message = response.choices[0].message["content"]

    # نضيف رد البوت كمان في التاريخ
    conversation_history.append({"role": "assistant", "content": bot_message})

    return bot_message


# 🎮 تجربة المحادثة
print(f"Chatbot: Hello {user_data['name']}! I'm MoveEasy, your smart assistant 😊 How can I help you today?")

while True:
    user_input = input("You😺: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Chatbot: Bye bye! 👋")
        break
    print("Chatbot:", ask_bot(user_input))
