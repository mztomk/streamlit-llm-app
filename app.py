from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage, AIMessage
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler



load_dotenv()

#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

import streamlit as st

st.title("専門家一問一答")
st.write("2種類の専門家があなたの質問にお答えします。")

st.write("\n")
st.write("##### 操作方法")
st.write("専門家を選択し、質問を入力してください。")
st.write("最後に「質問する」を押せば回答が返ってきます。")
st.write("\n")

selected_item = st.radio(
    "専門家を選択してください。",
    ["お金の専門家", "投資の専門家"]
)
st.write("\n")
input_message = st.text_input(label="質問を入力してください")

st.divider()
# メモリ機能を ConversationBufferMemory で実装
memory = ConversationBufferMemory(return_messages=True)

if selected_item == "お金の専門家":
    system_message = SystemMessage(content="あなたはお金の専門家です。ユーザーの質問に対して、分かりやすく丁寧に答えてください。")
else:
    system_message = SystemMessage(content="あなたは投資の専門家です。ユーザーの質問に対して、分かりやすく丁寧に答えてください。")

llm = ChatOpenAI(model_name="gpt-4o-mini", streaming=True, temperature=0.5)

if st.button("質問する"):
    if not input_message.strip():
        st.warning("質問を入力してください。")
    else:
        try:
            # システムメッセージとユーザーの質問のみで会話履歴を構成
            messages = [
                system_message,
                HumanMessage(content=input_message)
            ]
            response = ""
            with st.spinner("回答を生成中..."):
                response_placeholder = st.empty()
                for chunk in llm.stream(messages):
                    response += chunk.content
                    response_placeholder.write(response)
        except Exception as e:
            st.error(f"エラーが発生しました: {e}")
