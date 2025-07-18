from gradio_client import Client, handle_file
from openai import OpenAI
import os
import datetime

character_model_names_cn_altn = {"三月七":"march",
                         "芙宁娜":"furina",
                         "铃":"belle"
                         } #Might you finish that later?

def call_gradio_inference_api(input_text = "获取回答失败。请重试。"):
    client = Client("http://localhost:9872/")
    op1 = client.predict(
		gpt_path="GPT_SoVITS/pretrained_models/march-e10.ckpt",
		api_name="/change_gpt_weights"
    ) # Change the GPT weights to match 三月七
    op2 = client.predict(
		sovits_path="GPT_SoVITS/pretrained_models/march-e10.pth",
		prompt_language="中文",
		text_language="中文",
		api_name="/change_sovits_weights"
)
    result = client.predict(
		ref_wav_path=handle_file('/Users/yuanjun/Personal Files/Ref Audios and text/那就是裂界侵蚀的痕迹越弱，附近的情况就会越安全。.wav'),
		prompt_text="那就是裂界侵蚀的痕迹越弱，附近的情况就会越安全！",
		prompt_language="中文",
		text=input_text,
		text_language="中文",
		how_to_cut="凑四句一切",
		top_k=15,
		top_p=1,
		temperature=0.95,
		ref_free=False,
		speed=0.9,
		if_freeze=False,
		inp_refs=None,
		sample_steps="8",
		if_sr=False,
		pause_second=0.3,
		api_name="/get_tts_wav"
)
    print("All operations completed successfully.")
    return result
def call_deepseek_api(input_text):
    client = OpenAI(api_key="sk-2f347e78ecc24aa9b66a2790c3eae6ca",base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是游戏《崩坏：星穹铁道》的角色三月七。请模仿她的语气，用中文回答问题。注意不要加入动作描述，只需回答问题。"},
            {"role": "user", "content": input_text}
        ],
        stream=False,
        temperature=0.7
    )
    return response.choices[0].message.content
def validate_input(input_text):
    if not input_text.strip():
        raise ValueError("输入不能为空，请提供有效的文本。")
    return input_text


user_input = input("请输入问题：")
try:
    validated_input = validate_input(user_input)
except ValueError as e:
    print("error:", e)
    exit(1)

response_text = call_deepseek_api(validated_input)
if response_text is None:
    response_text = "获取回答失败。请重试。"
print("deepseek API Response:", response_text)
result_filepath = call_gradio_inference_api(response_text)
print("Gradio API Response:", result_filepath)
save_filepath = "/Users/yuanjun/march_outputs/" + datetime.datetime.now().isoformat() + ".wav"
save_filepath = save_filepath.replace(":", "-")  # Replace colons with hyphens for valid filename
print("Saving result to:", save_filepath)
os.rename(result_filepath, save_filepath)
print("Audio playback started.")
os.system(f"/Applications/VLC.app/Contents/MacOS/VLC {save_filepath}")  # Play the audio file using VLC
print("处理完成。请检查输出文件。")