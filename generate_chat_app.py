html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Simple Chat App</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f4f4; }
        #chat-container {
            width: 400px;
            margin: 50px auto;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 8px #ccc;
            padding: 20px;
        }
        #messages {
            height: 200px;
            overflow-y: auto;
            border: 1px solid #eee;
            margin-bottom: 15px;
            padding: 10px;
            background: #fafafa;
        }
        #input-area {
            display: flex;
        }
        #input-area input {
            flex: 1;
            padding: 8px;
            border: 1px solid #ccc;
            border-radius: 4px;
        }
        #input-area button {
            padding: 8px 16px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 4px;
            margin-left: 8px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div id="chat-container">
        <div id="messages"></div>
        <div id="input-area">
            <input type="text" id="chat-input" placeholder="Type a message..." />
            <button onclick="sendMessage()">Send</button>
        </div>
    </div>
    <script>
        function sendMessage() {
            var input = document.getElementById("chat-input");
            var messages = document.getElementById("messages");
            var text = input.value.trim();
            if (text) {
                var msgDiv = document.createElement("div");
                msgDiv.textContent = "You: " + text;
                messages.appendChild(msgDiv);
                input.value = "";
                messages.scrollTop = messages.scrollHeight;
            }
        }
    </script>
</body>
</html>
"""

with open("chat_app.html", "w") as f:
    f.write(html_content)

print("chat_app.html generated! Open it in your browser.")
