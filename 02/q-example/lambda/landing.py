import json

def handler(event, context):
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Feedback App</title>
    </head>
    <body>
        <h1>Welcome to Feedback App</h1>
        <form id="feedbackForm">
            <label for="message">Your Feedback:</label><br>
            <textarea id="message" name="message" rows="4" cols="50" required></textarea><br><br>
            <label for="email">Your Email:</label><br>
            <input type="email" id="email" name="email" required><br><br>
            <button type="submit">Submit Feedback</button>
        </form>
        
        <script>
        document.getElementById('feedbackForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            const message = document.getElementById('message').value;
            const email = document.getElementById('email').value;
            
            try {
                const response = await fetch('/feedbacks', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({message, email})
                });
                
                if (response.ok) {
                    alert('Feedback submitted successfully!');
                    document.getElementById('feedbackForm').reset();
                } else {
                    alert('Error submitting feedback');
                }
            } catch (error) {
                alert('Error submitting feedback');
            }
        });
        </script>
    </body>
    </html>
    """
    
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'text/html'
        },
        'body': html_content
    }