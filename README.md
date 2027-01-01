<img src="assets/header.svg" width="100%" alt="Andrew">

I'm Andrew, I enjoy building stuff.

Much of my work isn't public, so instead of code you'll find a walkthrough of what each project does.

## Featured work

<img src="assets/crew.svg" width="100%" alt="Crew: a desktop app for a team of AI agent bots, each on its own computer. Private repository.">

**Crew** is a desktop app for macOS and Windows that runs a team of AI agent bots. Each bot is a chat contact with its own job, workspace, tools, memory and schedule.

- Each bot works on its own screen in a cloud VM, never on your computer.
- Runs on your Claude subscription through Claude Code, or on any OpenAI-compatible API: DeepSeek, xAI, OpenAI, OpenRouter, Ollama or your own server.
- Bots can work on a schedule, ask for approval on what matters, and keep their own memory.
- Keys, bots and chats stay on your own machine and in your own accounts.
- Built with Electron, TypeScript and Swift, with installers for Apple Silicon Macs and Windows.

<br>

<img src="assets/submerge.svg" width="100%" alt="Submerge: a voice-and-screen agent for macOS. Private repository.">

**Submerge** is a macOS agent you talk to. Say or type a request: it looks at the screen, acts, and stops the moment you take over.

- Two modes: **Float** plans and answers without touching the Mac, and **Dive** clicks, types, scrolls and opens apps for you.
- Hands-free listening. It starts acting while you're still talking, and saying "no", "wait" or "instead" changes the plan.
- Touch the mouse or keyboard, or press Esc twice, to stop it. Risky steps need a click to approve, and it never types into password fields.
- Draws arrows, circles and notes over the screen to point things out.
- Built natively in Swift on macOS Accessibility and speech APIs.

<details>
<summary><b>▶ Watch the demo</b></summary>
<br>
<img src="assets/submerge.gif" width="100%" alt="Submerge demo: replying to a message by voice, changing its mind mid-sentence, and Float mode pointing without clicking">
</details>

<br>

<img src="assets/voyage.svg" width="100%" alt="Voyage: from a client's enquiry to a priced quotation. Private repository.">

**Voyage** is a quoting tool for marine outfitting jobs. It turns a client's enquiry email and Excel bill of quantities into a priced quotation in the company's own format.

- Reads the client's Excel list and flags lines that are missing a quantity.
- Fills in prices from past quotes, and marks which prices came from history and which were typed in by hand.
- Sends the quote to the boss for approval, then exports it ready to send.
- Built with Python, with a native Swift launcher for the Mac.

<details>
<summary><b>▶ Watch the demo</b></summary>
<br>
<img src="assets/voyage.gif" width="100%" alt="Voyage demo: enquiry, quantities, prices, approval and the finished quotation">
</details>

<br>

<img src="assets/apexsocial.svg" width="100%" alt="ApexSocial: write one post and publish it to Instagram and Facebook. Private repository.">

**ApexSocial** is a self-hosted social media manager. You write one post, it prepares a version for each platform, and you see exactly what will go out before anything is published. [Live demo ↗](https://apex-social-xi.vercel.app)

- Publishes to Instagram and Facebook Pages through Meta's official Graph APIs, with OAuth account connection.
- One confirmation screen shows the real image and caption for each platform before publishing.
- AI captions from a prompt or from the photo itself, plus AI image generation, editing and an AI video flow.
- Runs as one FastAPI process with a SQLite database and a single-page dashboard.

<details>
<summary><b>▶ See the app</b></summary>
<br>
<img src="assets/apexsocial.png" width="100%" alt="ApexSocial's Create AI Video screen">
</details>

## More projects

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/jarvis.svg" width="100%" alt="Jarvis: a Claude agentic OS for the Mac. Private repository.">
<br>
A Claude assistant for the Mac, used by voice or from an Obsidian plugin. A router sends each request to simple rules, a fast model, or Claude Code and Codex for real work, and everything it learns is kept in an Obsidian vault.
</td>
<td width="50%" valign="top">
<img src="assets/ultron.svg" width="100%" alt="Ultron: see what a coding agent does, step by step. Private repository.">
<br>
An AI coding agent with its own harness that teaches itself. A planner, builders and a reviewer work in throwaway copies of your project until there is evidence the job is done. Every run adds to a per-project "brain" of rules and lessons, and the whole session is drawn as a live canvas anyone can follow.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/quantme.svg" width="100%" alt="QuantMe: stock research made easy for beginners. Private repository.">
<br>
A stock research dashboard for beginners. Buy, Hold, Wait or Sell signals need backtested technicals, fundamentals and news to agree. It also gives price plans, fair value (DCF) estimates and a live five-minute forecast.
</td>
<td width="50%" valign="top">
<img src="assets/apexbot.svg" width="100%" alt="ApexBot: a customized build of the open-source OpenMausBot. Private repository.">
<br>
My take on the open-source <a href="https://github.com/milind-soni/OpenMausBot">OpenMausBot</a>, and the inspiration for Crew. AI bots are your chat contacts, and I added taking over a bot's cloud computer from a card in the chat, secure Vault logins, Instagram posting playbooks, and checks that catch bots hiding failed steps.
</td>
</tr>
</table>

## Website development

<img src="assets/websites.svg" width="100%" alt="Website development: 140+ small-business websites.">

I've designed and built more than 140 websites for small businesses, including salons, cafés, bakeries, florists, pet shops, tuition centres, and aircon and engineering firms. Each one is mobile-friendly and fast, and built around the business's services, reviews and contact options.

Also built:

- **Orientation AI Bot**: an OpenAI-powered support agent that answers customers inside a self-hosted Chatwoot inbox, starting with Telegram. Python and Docker.

## Data and machine learning

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/andewng/CARES-Project"><img src="assets/cares.svg" width="100%" alt="CARES Project. Public repository."></a>
<br>
<a href="https://github.com/andewng/CARES-Project"><b>CARES Project</b></a>: reproduces and extends the Chan et al. (2018) CARES calculator, which predicts death and unplanned ICU admission after surgery. Data wrangling, ML modelling and a Power BI analysis.
</td>
<td width="50%" valign="top">
<a href="https://github.com/andewng/Football-Analysis"><img src="assets/football.svg" width="100%" alt="Football Analysis. Public repository."></a>
<br>
<a href="https://github.com/andewng/Football-Analysis"><b>Football Analysis</b></a>: scrapes player data, groups players with K-means clustering, and finds similar players for scouting.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/andewng/NASDAQ-Analysis"><img src="assets/nasdaq.svg" width="100%" alt="NASDAQ Analysis. Public repository."></a>
<br>
<a href="https://github.com/andewng/NASDAQ-Analysis"><b>NASDAQ Analysis</b></a>: a Streamlit app for stock analysis and price simulation, plus a machine learning valuation notebook.
</td>
<td width="50%" valign="top">
<a href="https://github.com/andewng/Facial_Recognition_App"><img src="assets/faceapp.svg" width="100%" alt="Facial Recognition App. Public repository."></a>
<br>
<a href="https://github.com/andewng/Facial_Recognition_App"><b>Facial Recognition App</b></a>: detects, recognises and verifies faces, including several faces at once, in a Streamlit app built on dlib.
</td>
</tr>
</table>

<a href="https://github.com/andewng/Deep-Learning-Projects"><img src="assets/deeplearning.svg" width="100%" alt="Deep Learning: a CNN food classifier, an RNN review scorer and an LSTM text generator. Public repository."></a>

[**Deep Learning**](https://github.com/andewng/Deep-Learning-Projects): three TensorFlow and Keras projects, each tuned step by step from a baseline model.

- **Food classifier:** a CNN that recognises dishes from photos, improved with upscaling and data augmentation.
- **Review scores:** an RNN that predicts a review's star score from its text, with cleaning for emojis and non-English reviews.
- **Text generator:** a character-level LSTM that writes text one letter at a time, comparing SimpleRNN, LSTM and GRU layers.

<a href="https://github.com/andewng/Text-Analysis-Projects"><img src="assets/text-analysis.svg" width="100%" alt="Text Analysis: keyword and association rule mining on BBC news articles. Public repository."></a>

[**Text Analysis**](https://github.com/andewng/Text-Analysis-Projects): keyword and association rule mining on 2,225 BBC news articles.

- Cleans the text and compares lemmatising with stemming, then builds bag-of-words and TF-IDF matrices.
- Pulls out each article's top TF-IDF keywords and mines them with Apriori, tuning support and confidence to get a useful number of rules.
- Maps the rules as a network, surfacing pairs like *democrat ↔ liberal*, *immigration → tory* and *aviator → film*.

## Connect

[LinkedIn](https://www.linkedin.com/in/andrew-ng-814a87238/) · [Carousell](https://www.carousell.sg/p/cheapest-python-power-bi-assignment-project-help-debug-tutoring-1348474865/)
