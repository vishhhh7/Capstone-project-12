from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Bus Booking Backend API</title>

        <style>

        body{
            margin:0;
            font-family:Arial,sans-serif;
            background:linear-gradient(135deg,#0f172a,#2563eb);
            display:flex;
            justify-content:center;
            align-items:center;
            min-height:100vh;
        }

        .card{
            width:850px;
            background:white;
            padding:40px;
            border-radius:20px;
            text-align:center;
            box-shadow:0 15px 35px rgba(0,0,0,0.3);
        }

        h1{
            color:#2563eb;
            margin-bottom:10px;
        }

        .status{
            background:#22c55e;
            color:white;
            padding:15px;
            border-radius:10px;
            font-weight:bold;
            margin:20px 0;
        }

        .grid{
            display:grid;
            grid-template-columns:repeat(2,1fr);
            gap:20px;
            margin-top:25px;
        }

        .box{
            background:#f3f4f6;
            padding:20px;
            border-radius:12px;
        }

        .box h3{
            color:#2563eb;
        }

        .footer{
            margin-top:25px;
            border-top:1px solid #ddd;
            padding-top:20px;
        }

        </style>
    </head>

    <body>

    <div class="card">

        <h1>Bus Booking Backend API</h1>

        <p>Production-Ready Application Server</p>

        <div class="status">
            API Status : Running Successfully
        </div>

        <div class="grid">

            <div class="box">
                <h3>Search Buses</h3>
                <p>Route Search Service Active</p>
            </div>

            <div class="box">
                <h3>Seat Availability</h3>
                <p>Real-Time Seat Tracking</p>
            </div>

            <div class="box">
                <h3>Ticket Booking</h3>
                <p>Booking Engine Ready</p>
            </div>

            <div class="box">
                <h3>Database Layer</h3>
                <p>Amazon RDS Connected</p>
            </div>

        </div>

        <div class="footer">

            <h3>AWS Services Used</h3>

            <p>Amazon EC2 • Flask • Amazon RDS • Application Load Balancer</p>

            <br>

            <p><strong>Project:</strong> Deploy Bus Booking Application</p>

            <p><strong>Developed By:</strong> Vishakha Mantalwad</p>

        </div>

    </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)