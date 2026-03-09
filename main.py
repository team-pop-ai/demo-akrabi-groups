import os
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <title>Akrabi Groups - AI-Powered Student Networking Platform</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #2196F3 0%, #1976D2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            font-weight: 300;
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .solutions-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 30px;
            padding: 40px;
        }
        
        .solution-card {
            background: #f8f9fa;
            border-radius: 15px;
            padding: 30px;
            border-left: 5px solid #2196F3;
            position: relative;
            transition: transform 0.2s ease;
        }
        
        .solution-card:hover {
            transform: translateY(-5px);
        }
        
        .solution-card h3 {
            color: #1976D2;
            font-size: 1.4em;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
        }
        
        .solution-card .icon {
            width: 40px;
            height: 40px;
            background: #2196F3;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 15px;
            font-size: 1.2em;
        }
        
        .solution-card p {
            color: #666;
            line-height: 1.6;
            margin-bottom: 20px;
        }
        
        .live-demo-badge {
            background: #4CAF50;
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: 600;
            display: inline-block;
        }
        
        .stats {
            background: #f1f3f4;
            padding: 30px 40px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 30px;
        }
        
        .stat {
            text-align: center;
        }
        
        .stat-number {
            font-size: 2.5em;
            color: #1976D2;
            font-weight: bold;
            display: block;
        }
        
        .stat-label {
            color: #666;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .workflow {
            padding: 40px;
            background: white;
        }
        
        .workflow h2 {
            text-align: center;
            margin-bottom: 30px;
            color: #1976D2;
        }
        
        .workflow-steps {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
        }
        
        .workflow-step {
            flex: 1;
            min-width: 200px;
            text-align: center;
            padding: 20px;
        }
        
        .workflow-step .step-number {
            width: 50px;
            height: 50px;
            background: #2196F3;
            color: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            margin: 0 auto 15px;
        }
        
        .workflow-step h4 {
            color: #1976D2;
            margin-bottom: 10px;
        }
        
        .arrow {
            color: #ccc;
            font-size: 2em;
            margin: 0 10px;
        }
        
        @media (max-width: 768px) {
            .arrow { display: none; }
            .workflow-steps { flex-direction: column; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Akrabi Groups</h1>
            <p>AI-Powered Student-Entrepreneur Networking Platform</p>
        </div>
        
        <div class="stats">
            <div class="stat">
                <span class="stat-number">3</span>
                <span class="stat-label">AI Solutions Ready</span>
            </div>
            <div class="stat">
                <span class="stat-number">100%</span>
                <span class="stat-label">Automation Coverage</span>
            </div>
            <div class="stat">
                <span class="stat-number">24/7</span>
                <span class="stat-label">Availability</span>
            </div>
        </div>
        
        <div class="workflow">
            <h2>Automated Student-Entrepreneur Matching Workflow</h2>
            <div class="workflow-steps">
                <div class="workflow-step">
                    <div class="step-number">1</div>
                    <h4>Voice Screening</h4>
                    <p>AI agent conducts initial student interviews</p>
                </div>
                <div class="arrow">→</div>
                <div class="workflow-step">
                    <div class="step-number">2</div>
                    <h4>Smart Matching</h4>
                    <p>Algorithm matches profiles to entrepreneur projects</p>
                </div>
                <div class="arrow">→</div>
                <div class="workflow-step">
                    <div class="step-number">3</div>
                    <h4>Report Generation</h4>
                    <p>Automated analysis and recommendations</p>
                </div>
                <div class="arrow">→</div>
                <div class="workflow-step">
                    <div class="step-number">4</div>
                    <h4>Content Creation</h4>
                    <p>SEO-optimized social media posts</p>
                </div>
            </div>
        </div>
        
        <div class="solutions-grid">
            <div class="solution-card">
                <h3>
                    <div class="icon">🎤</div>
                    Voice Agent for Student Screening
                </h3>
                <p>Handles inbound student inquiries with intelligent voice/chat interface. Conducts screening interviews using your standard questions and automatically captures all relevant profile information.</p>
                <div class="live-demo-badge">
                    ✅ Built & Ready — Founder will demo live
                </div>
            </div>
            
            <div class="solution-card">
                <h3>
                    <div class="icon">🎯</div>
                    Student-Entrepreneur Matching Engine
                </h3>
                <p>AI-powered matching algorithm that analyzes student profiles against entrepreneur project requirements. Provides detailed compatibility scores and match reasoning for every opportunity.</p>
                <div class="live-demo-badge">
                    ✅ Built & Ready — Founder will demo live
                </div>
            </div>
            
            <div class="solution-card">
                <h3>
                    <div class="icon">📝</div>
                    SEO Content Creation Tool
                </h3>
                <p>Automatically generates engaging social media content about successful student-entrepreneur matches. Creates SEO-optimized posts with relevant hashtags to grow your network reach.</p>
                <div class="live-demo-badge">
                    ✅ Built & Ready — Founder will demo live
                </div>
            </div>
        </div>
    </div>
</body>
</html>
    """)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)