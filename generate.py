import yaml
import os
import requests

def generate_site():
    # 1. Load Single Source of Truth
    with open('content.yml', 'r') as file:
        data = yaml.safe_load(file)

    # 2. Call Token-Based AI API to polish content
    api_key = os.getenv("LLM_API_KEY")
    prompt = f"Convert the following rough notes into 3 professional, concise paragraphs for a consulting website. Use HTML <p> and <strong> tags for formatting. Rough notes: {data['rough_services_notes']}"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "gpt-3.5-turbo", # Or whichever pay-per-token model you prefer
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    
    print("Calling AI API to generate professional copy...")
    response = requests.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers)
    
    if response.status_code == 200:
        ai_content = response.json()['choices'][0]['message']['content']
    else:
        print("API Error:", response.text)
        ai_content = "<p>Error generating content. Please check API key.</p>"

    # 3. Inject into Template
    with open('template.html', 'r') as file:
        template = file.read()

    html_output = template.replace("{{name}}", data['name'])
    html_output = html_output.replace("{{tagline}}", data['tagline'])
    html_output = html_output.replace("{{contact_email}}", data['contact_email'])
    html_output = html_output.replace("{{ai_generated_content}}", ai_content)

    # 4. Save final output
    os.makedirs('public', exist_ok=True)
    with open('public/index.html', 'w') as file:
        file.write(html_output)
    print("Successfully generated public/index.html")

if __name__ == "__main__":
    generate_site()
