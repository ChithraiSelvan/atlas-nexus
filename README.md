# Atlas Nexus

AI-Powered Executive Intelligence Platform built with Microsoft Foundry, GPT-4.1 Mini, Python, and React.

## Overview

Atlas Nexus is an Executive Intelligence Platform that enables business leaders to interact with enterprise data using natural language. Instead of manually reviewing dashboards, reports, spreadsheets, and policy documents, executives can simply ask questions and receive real-time business insights, risk analysis, and company knowledge.

The platform combines business intelligence, organizational knowledge, and AI-powered decision support into a single executive dashboard.

---

## Key Features

### 1. Sales Intelligence
Analyze business performance across multiple time periods.

Example Questions:
- How was sales today?
- How was sales this week?
- Why revenue changed this week?
- How was sales this month?
- How was sales this quarter?
- How was sales this year?
- Why sales dropped?

### 2. Customer Intelligence
Understand customer behavior and retention risks.

Example Questions:
- Why are customers leaving?

### 3. Workforce Intelligence
Monitor workforce health and employee attrition.

Example Questions:
- Why are employees leaving?

### 4. Project Intelligence
Identify project risks and delivery concerns.

Example Questions:
- Which projects are at risk?

### 5. Company Policy Intelligence
Retrieve company policies through natural language questions.

Example Questions:
- What is maternity leave policy?
- What is paternity leave policy?
- What is annual leave policy?
- What is the work from home policy?
- What is the travel policy?
- What is the employee handbook?

### 6. Executive Decision Intelligence
Provide executive-level recommendations and business priorities.

Example Questions:
- What should I focus on today?

---

## Technology Stack

### Frontend
- React.js
- Vite
- JavaScript

### Backend
- Python
- FastAPI

### AI Platform
- Microsoft Foundry
- GPT-4.1 Mini

### Data Processing
- Pandas
- Enterprise Datasets
- Company Knowledge Documents

---

## Architecture

Atlas Nexus follows a multi-agent architecture.

1. Executive submits a question through the dashboard.
2. Microsoft Foundry receives and processes the request.
3. GPT-4.1 Mini identifies the intent.
4. The request is routed to the appropriate intelligence module.
5. Business data or policy documents are analyzed.
6. Executive insights are generated and displayed.

---

## Datasets

The platform uses realistic enterprise datasets including:

- 50,000 Sales & Order Records
- 50,000 Customer Records
- 1,200 Employee Records
- 75,000 Email Records
- 8,000 Knowledge Base Articles
- Enterprise Project Data
- Company Policy Documents

---

## Project Structure

```bash
AtlasNexus/
│
├── backend/
│   ├── agents/
│   ├── routes/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.jsx
│
├── datasets/
│   └── company_documents/
│
├── requirements.txt
├── package.json
└── README.md
```

## Installation

### Backend Setup

```bash
python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

### Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```bash
http://127.0.0.1:8000
```

Frontend URL:

```bash
http://localhost:5173
```

---

## Business Value

Atlas Nexus helps organizations:

- Reduce manual reporting efforts
- Improve executive decision-making
- Identify business risks faster
- Retrieve company knowledge instantly
- Increase operational visibility
- Enable AI-powered leadership support

---

## Future Enhancements

1. Real-time ERP integration
2. CRM integration
3. Microsoft Teams integration
4. Outlook integration
5. Predictive analytics
6. Revenue forecasting
7. Advanced RAG architecture
8. Voice-enabled executive assistant
9. Autonomous AI agents

---

## Built For

Microsoft Agents League Hackathon 2026

Built using Microsoft Foundry and GPT-4.1 Mini to demonstrate how AI agents can transform executive decision-making and enterprise knowledge retrieval.

---

## Author

### Chithrai Selvan

Solutions Engineer | AI Developer

GitHub:
https://github.com/ChithraiSelvan

Project Repository:
https://github.com/ChithraiSelvan/atlas-nexus

Youtube: 
https://youtu.be/H-y7luYbJHg
