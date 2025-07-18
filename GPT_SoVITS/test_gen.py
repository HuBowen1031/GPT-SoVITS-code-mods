from gradio_client import Client, handle_file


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
	return result

if __name__ == "__main__":
	try:
		print(call_gradio_inference_api("测试一下能不能正常运行。"))
	except Exception:
		print(f"NOT AVAIL: {Exception}")
    