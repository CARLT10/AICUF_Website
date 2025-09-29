from django.shortcuts import render

# Create your views here.
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
import requests
import re




@csrf_exempt
def chatbot_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            message = data.get("message", "")


            # Replace with your actual OpenRouter API key
            api_key = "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"


            headers = {
                "Authorization": f"Bearer {api_key}",
                "HTTP-Referer": "http://localhost:8000",  # or your production site
                "X-Title": "AICUF Chatbot",
                "Content-Type": "application/json",
            }


            system_prompt = """
            You are a helpful assistant providing concise and clear responses. Format your answers clearly with:
            - Short paragraphs
            - Use bold for important terms or headings
            - Use bullet points for lists
            - Keep responses concise but informative
            """


            payload = {
                "model": "deepseek/deepseek-chat:free",  # or any other OpenRouter model
                "messages": [
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {"role": "user", "content": message},
                ],
            }


            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=payload,
            )


            if response.status_code != 200:
                return JsonResponse(
                    {"reply": f"API error: {response.status_code}, {response.text}"}
                )


            result = response.json()


            # Extract the reply content from the API response
            reply = result.get("choices", [{}])[0].get("message", {}).get("content", "No reply found.")
           
            # Format the response with proper HTML
            formatted_reply = format_chatbot_response(reply)
           
            return JsonResponse({"reply": formatted_reply})


        except Exception as e:
            return JsonResponse({"reply": f"Sorry, something went wrong: {str(e)}"})


    return JsonResponse({"error": "Invalid request"}, status=400)




def format_chatbot_response(text):
    """
    Format the chatbot response with proper HTML structure
    """
    # Step 1: Format headings and important terms
    # Replace markdown-style headings and bold text
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
   
    # Step 2: Format paragraphs properly
    # Split by double newlines to identify paragraphs
    paragraphs = text.split('\n\n')
    formatted_paragraphs = []
   
    for paragraph in paragraphs:
        paragraph = paragraph.strip()
        if not paragraph:
            continue
           
        # Handle bullet points with dash
        if paragraph.startswith('- '):
            lines = paragraph.split('\n- ')
            bullet_list = '<ul style="margin-left: 20px; margin-bottom: 15px;">'
            for i, line in enumerate(lines):
                if i == 0:
                    bullet_list += f'<li style="margin-bottom: 5px;">{line[2:]}</li>'
                else:
                    bullet_list += f'<li style="margin-bottom: 5px;">{line}</li>'
            bullet_list += '</ul>'
            formatted_paragraphs.append(bullet_list)
       
        # Handle numbered lists
        elif re.match(r'^\d+\.', paragraph):
            lines = re.split(r'\n\d+\. ', paragraph)
            numbered_list = '<ol style="margin-left: 20px; margin-bottom: 15px;">'
            for i, line in enumerate(lines):
                if i == 0:
                    # Remove the leading number from the first item
                    first_item = re.sub(r'^\d+\. ', '', line)
                    numbered_list += f'<li style="margin-bottom: 5px;">{first_item}</li>'
                else:
                    numbered_list += f'<li style="margin-bottom: 5px;">{line}</li>'
            numbered_list += '</ol>'
            formatted_paragraphs.append(numbered_list)
       
        # Handle section titles that end with colon
        elif re.match(r'^[A-Za-z\s]+:$', paragraph):
            formatted_paragraphs.append(f'<h3 style="margin-top: 15px; margin-bottom: 10px; font-weight: bold;">{paragraph}</h3>')
       
        # Regular paragraphs
        else:
            # Process any remaining single newlines as line breaks
            paragraph = paragraph.replace('\n', '<br>')
            formatted_paragraphs.append(f'<p style="margin-bottom: 12px;">{paragraph}</p>')
   
    # Join all formatted paragraphs
    formatted_text = ''.join(formatted_paragraphs)
   
    # Final wrapper with appropriate styling
    return f'<div style="font-size: 14px; line-height: 1.5; color: #333;">{formatted_text}</div>'


