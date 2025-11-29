import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"


headers = {
    'Content-Type': 'application/json'
}

history =[]

##Create BE

def generate_response(prompt):
    history.append(prompt)
    final_prompt = "\n".join(history)

    data = {
        "model":"EvilCode",
        "prompt": final_prompt,
        "stream": False
    }
    api_response = requests.post(url, headers=headers, json=data)
    
    if api_response.status_code == 200:
        response_text = api_response.text
        data=json.loads(response_text)
        actual_response = data["response"]
        history.append(actual_response)
        return actual_response
    else:
        return "Error: " + str(api_response.text)


##Create FE

inteface = gr.Interface(
    fn=generate_response,
    inputs=gr.Textbox(lines=4,placeholder="Enter your prompt"),
    outputs="text",
    title="EvilCode",
    description="EvilCode is a code teaching assistant created by Prathamesh"   
)

inteface.launch()
