# My Career Tree

A career-guidance web application that maps a user's skills and interests to relevant career paths, using an LLM to generate personalized recommendations.

## What this is
Choosing a career path is overwhelming, especially with so many options and so little structured guidance available. My Career Tree takes a user's skills and interests as input and returns a set of relevant career paths, visualized as a tree, to help make that decision less overwhelming.

## How it works
1. The user provides their skills and interests through the web interface.
2. The Python backend processes this input and prompts an LLM to generate matching career path recommendations.
3. The frontend renders these recommendations as an interactive tree/diagram, making the relationships between skills and possible careers easy to explore visually.

## Tech stack
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, Radix UI, Recharts, Mermaid (for the tree diagram)
- **Backend:** Python, LLM-based recommendation logic

## Running it locally
1. Install frontend dependencies: `npm install`
2. Install backend dependencies: `pip install -r requirements.txt`
3. Run `start_app.bat` (Windows) to launch the app, or see `INSTALL_REQUIREMENTS.md` for manual setup steps.
4. For development, `npm run dev` starts the Vite dev server.

## Why I built this
As a fresher navigating my own career decisions, I wanted a tool that could turn a vague list of skills and interests into a concrete set of career directions — something I wish existed when I was figuring out my own path.

## Author
Vani Pisini
[LinkedIn](https://linkedin.com/in/vani-pisini)
