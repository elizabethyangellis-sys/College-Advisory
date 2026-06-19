from flask import Flask
from flask import request
from openai import OpenAI
app = Flask(__name__)

client=OpenAI(api_key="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")

@app.route("/")
def home():
    with open("home.html") as f:
        return f.read()

@app.route("/format.css")
def format():
    with open("format.css") as f:
        return f.read()

@app.route("/examples")
def examples():
    with open("examples.html") as f:
        return f.read()
    
@app.route("/princeton")
def princeton():
    with open("princeton.html") as f:
        return f.read()

@app.route("/havard")
def harvard():
    with open("havard.html") as f:
        return f.read()

@app.route("/mit")
def mit():
    with open("mit.html") as f:
        return f.read()

@app.route("/standford")
def standford():
    with open("standford.html") as f:
        return f.read()
    
@app.route("/yaleu")
def yaleu():
    with open("yale.html") as f:
        return f.read()

@app.route("/caltech")
def caltech():
    with open("caltech.html") as f:
        return f.read()

@app.route("/ubc")
def ubc():
    with open("ubc.html") as f:
        return f.read()

@app.route("/pennsylvania")
def pennsylvania():
    with open("u of pennsylvania.html") as f:
        return f.read()

@app.route("/chicago")
def chicago():
    with open("university chicago.html") as f:
        return f.read()

@app.route("/johnshopkins")
def johnshopkins():
    with open("johns hopkins.html") as f:
        return f.read()
    
@app.route("/advice")
def advice():
    with open("advice.html") as f:
        return f.read()

@app.route("/ask")
def ask():
    q = request.args.get("q")
    with open("answer.html") as f:
        html=f.read()
    html=html.replace("QUESTION_HERE",q)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {    
                "role": "system",
                "content": """
                You are a friendly AI assistant that recommends students to the 
                coleagues; MIT (Massachusetts Institute of Technology), Princeton,  
                Havard, Standford, Yale, California Institute of Technology (Caltech), 
                Columbia University, University of California, Berkeley (UCB), University 
                of Chicago and Johns Hopkins University based on their traits. Also, don't
                 write a whole essay just a few sentences explaining why.
                """
            },
            {
                "role": "user",
                "content": q
            }
        ]
    )
    answer=response.choices[0].message.content
    html=html.replace("ANSWER_HERE",answer)
    return html

if __name__ == "__main__":
    app.run(debug = True, host = "127.0.0.1", port = 5000)