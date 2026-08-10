import os
import subprocess

latex_template = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\usepackage{array}
\usepackage{amsmath}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{microtype}
\usepackage{tcolorbox}

% Configure page headers and footers
\pagestyle{fancy}
\fancyhf{}
\rhead{\small External Internship Logbook (CodSoft)}
\lhead{\small RV University | Week __WEEK_NUM__}
\rfoot{\small Page \thepage}
\lfoot{\small AI/ML Track}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

% Define custom column alignment and wrapping
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{C}[1]{>{\centering\arraybackslash}p{#1}}

\begin{document}

% Manually formatted title block to prevent header overlapping
\begin{center}
    \textbf{\Large RV UNIVERSITY}\\
    \textbf{\large School of Computer Science and Engineering}\\
    \vspace{0.15in}
    \textbf{\Large WEEKLY PROGRESS DIARY (LOGBOOK) -- WEEK __WEEK_NUM__}\\
    \vspace{0.05in}
    \textbf{\large External AI/ML Internship at CodSoft}\\
    \vspace{0.15in}
    \small
    \textbf{Student Name:} Sreeram Lagisetty \quad | \quad \textbf{USN:} 1RUA24CSE0219 \quad | \quad \textbf{Duration:} __WEEK_DATES__
\end{center}

\vspace{0.1in}
\begin{tcolorbox}[colback=blue!5!white,colframe=blue!75!black,title=Internship Compliance Metrics (Week __WEEK_NUM__)]
    \textbf{Log Period:} Week __WEEK_NUM__ \hfill \textbf{Working Days:} 5 Days \\
    \textbf{Hours Logged this Week:} __WEEK_HOURS__ Hours \hfill \textbf{Topic:} __WEEK_TOPIC__
\end{tcolorbox}

\section*{Week __WEEK_NUM__: __WEEK_TITLE__}
\begin{center}
\begin{tabular}{L{2.8cm} C{1.2cm} L{10.5cm}}
    \toprule
    \textbf{Date} & \textbf{Hours} & \textbf{Technical Tasks Performed} \\
    \midrule
    __TABLE_ROWS__
    \bottomrule
\end{tabular}
\end{center}

\vspace{0.1in}
\begin{tcolorbox}[colback=gray!5!white,colframe=gray!60!black,title=Weekly Review (Week __WEEK_NUM__)]
    \begin{itemize}
        \item \textbf{Technical Assessment:} __REVIEW_ASSESSMENT__
        \item \textbf{Implementation Status:} __REVIEW_STATUS__
    \end{itemize}
\end{tcolorbox}

\vspace{0.4in}
\begin{flushright}
\begin{tabular}{@{}c@{}}
    \rule{5cm}{0.4pt} \\
    \textbf{Student Signature} \\
    Sreeram Lagisetty
\end{tabular}
\end{flushright}

\end{document}
"""

consolidated_latex_template = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=1in]{geometry}
\usepackage{longtable}
\usepackage{booktabs}
\usepackage{array}
\usepackage{amsmath}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{microtype}
\usepackage{tcolorbox}

% Configure page headers and footers
\pagestyle{fancy}
\fancyhf{}
\rhead{\small External Internship Logbook (CodSoft)}
\lhead{\small RV University}
\rfoot{\small Page \thepage}
\lfoot{\small AI/ML Track}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

% Define custom column alignment and wrapping
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{C}[1]{>{\centering\arraybackslash}p{#1}}

\begin{document}

% Manually formatted title block to prevent header overlapping
\begin{center}
    \textbf{\Large RV UNIVERSITY}\\
    \textbf{\large School of Computer Science and Engineering}\\
    \vspace{0.15in}
    \textbf{\Large WEEKLY PROGRESS DIARY (LOGBOOK)}\\
    \vspace{0.05in}
    \textbf{\large External AI/ML Internship at CodSoft}\\
    \vspace{0.15in}
    \small
    \textbf{Student Name:} Sreeram Lagisetty \quad | \quad \textbf{USN:} 1RUA24CSE0219 \quad | \quad \textbf{Duration:} May 18, 2026 -- July 10, 2026
\end{center}

\vspace{0.1in}
\begin{tcolorbox}[colback=blue!5!white,colframe=blue!75!black,title=Internship Compliance Metrics]
    \textbf{Total Weeks Logged:} 8 Weeks \hfill \textbf{Total Days:} 40 Working Days \\
    \textbf{Total Hours Logged:} 127 Hours \hfill \textbf{Target Subsystems:} Chatbot, Recommender, Tic-Tac-Toe AI
\end{tcolorbox}

__WEEKS_CONTENT__

\vspace{0.4in}
\begin{flushright}
\begin{tabular}{@{}c@{}}
    \rule{5cm}{0.4pt} \\
    \textbf{Student Signature} \\
    Sreeram Lagisetty
\end{tabular}
\end{flushright}

\end{document}
"""

consolidated_week_block_latex = r"""
\section*{Week __WEEK_NUM__: __WEEK_TITLE__}
\begin{longtable}{L{2.8cm} C{1.2cm} L{10.5cm}}
    \toprule
    \textbf{Date} & \textbf{Hours} & \textbf{Technical Tasks Performed} \\
    \midrule
    \endhead
    \bottomrule
    \endfoot
    \bottomrule
    \endlastfoot
    __TABLE_ROWS__
\end{longtable}

\begin{tcolorbox}[colback=gray!5!white,colframe=gray!60!black,title=Weekly Review (Week __WEEK_NUM__)]
    \begin{itemize}
        \item \textbf{Technical Assessment:} __REVIEW_ASSESSMENT__
        \item \textbf{Implementation Status:} __REVIEW_STATUS__
    \end{itemize}
\end{tcolorbox}
\newpage
"""

consolidated_html_template = r"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weekly Progress Diary (Logbook) - RV University</title>
    <style>
        :root {
            --primary-color: #1e3a8a;
            --primary-light: #eff6ff;
            --primary-border: #3b82f6;
            --text-color: #1f2937;
            --text-muted: #4b5563;
            --border-color: #d1d5db;
            --card-bg: #f9fafb;
            --card-border: #9ca3af;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            color: var(--text-color);
            line-height: 1.5;
            margin: 0;
            padding: 0;
            background-color: #f3f4f6;
        }

        .page-container {
            max-width: 800px;
            margin: 2rem auto;
            background-color: #ffffff;
            padding: 3rem;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            border-radius: 8px;
        }

        .header {
            text-align: center;
            border-bottom: 2px solid var(--primary-color);
            padding-bottom: 1.5rem;
            margin-bottom: 2rem;
        }

        .header h1 {
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--primary-color);
            margin: 0 0 0.5rem 0;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .header h2 {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text-color);
            margin: 0 0 0.5rem 0;
        }

        .header p {
            font-size: 0.95rem;
            color: var(--text-muted);
            margin: 0;
        }

        .meta-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
            margin-bottom: 2rem;
            background-color: var(--primary-light);
            border: 1px solid var(--primary-border);
            padding: 1.25rem;
            border-radius: 6px;
        }

        .meta-item {
            font-size: 0.95rem;
        }

        .meta-item strong {
            color: var(--primary-color);
        }

        h3.week-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--primary-color);
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 0.5rem;
            margin-top: 2rem;
            margin-bottom: 1rem;
        }

        table.log-table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 1.5rem;
            font-size: 0.9rem;
        }

        table.log-table th {
            background-color: var(--primary-color);
            color: #ffffff;
            font-weight: 600;
            text-align: left;
            padding: 0.75rem;
            border: 1px solid var(--primary-color);
        }

        table.log-table td {
            padding: 0.75rem;
            border: 1px solid var(--border-color);
            vertical-align: top;
        }

        table.log-table tr:nth-child(even) {
            background-color: #f9fafb;
        }

        .date-col {
            width: 20%;
            font-weight: 600;
        }

        .hours-col {
            width: 10%;
            text-align: center;
        }

        .tasks-col {
            width: 70%;
            text-align: justify;
        }

        .feedback-box {
            background-color: var(--card-bg);
            border-left: 4px solid var(--card-border);
            padding: 1rem 1.25rem;
            margin-bottom: 3rem;
            border-radius: 0 4px 4px 0;
        }

        .feedback-box h4 {
            margin: 0 0 0.5rem 0;
            color: var(--text-color);
            font-size: 0.95rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .feedback-box ul {
            margin: 0;
            padding-left: 1.25rem;
            font-size: 0.9rem;
            color: var(--text-muted);
        }

        .feedback-box li {
            margin-bottom: 0.5rem;
        }

        .signature-box {
            margin-top: 3rem;
            display: flex;
            justify-content: flex-end;
            font-size: 0.95rem;
        }

        .signature-line {
            width: 200px;
            border-top: 1px solid var(--text-color);
            text-align: center;
            padding-top: 0.5rem;
        }

        @media print {
            body {
                background-color: #ffffff;
                color: #000000;
            }

            .page-container {
                box-shadow: none;
                padding: 0;
                margin: 0;
                max-width: 100%;
            }

            .week-section {
                page-break-inside: avoid;
            }

            .page-break {
                page-break-before: always;
            }

            .feedback-box {
                background-color: #ffffff;
                border: 1px solid var(--card-border);
                border-left: 4px solid var(--card-border);
            }
        }
    </style>
</head>
<body>

    <div class="page-container">
        
        <div class="header">
            <h1>RV University</h1>
            <h2>School of Computer Science and Engineering</h2>
            <p><strong>Weekly Progress Diary (Logbook)</strong></p>
            <p>External AI/ML Internship at CodSoft (Review 1 Evaluation)</p>
        </div>

        <div class="meta-grid">
            <div class="meta-item"><strong>Student Name:</strong> Sreeram Lagisetty</div>
            <div class="meta-item"><strong>USN:</strong> 1RUA24CSE0219</div>
            <div class="meta-item"><strong>Duration:</strong> May 18, 2026 – July 10, 2026 (8 Weeks)</div>
            <div class="meta-item"><strong>Subsystems:</strong> Chatbot, Recommender, Tic-Tac-Toe AI</div>
            <div class="meta-item"><strong>Total Working Days:</strong> 40 Days</div>
            <div class="meta-item"><strong>Total Hours Logged:</strong> 127 Hours</div>
        </div>

        __WEEKS_CONTENT__

        <div class="signature-box">
            <div class="signature-line">
                <strong>Student Signature</strong><br>
                Sreeram Lagisetty
            </div>
        </div>

    </div>

</body>
</html>
"""

consolidated_week_block_html = r"""
        <div class="week-section">
            <h3 class="week-title">Week __WEEK_NUM__: __WEEK_TITLE__</h3>
            <table class="log-table">
                <thead>
                    <tr>
                        <th class="date-col">Date</th>
                        <th class="hours-col">Hours</th>
                        <th class="tasks-col">Technical Tasks Performed</th>
                    </tr>
                </thead>
                <tbody>
                    __TABLE_ROWS__
                </tbody>
            </table>

            <div class="feedback-box">
                <h4>Weekly Review (Week __WEEK_NUM__)</h4>
                <ul>
                    <li><strong>Technical Assessment:</strong> __REVIEW_ASSESSMENT__</li>
                    <li><strong>Implementation Status:</strong> __REVIEW_STATUS__</li>
                </ul>
            </div>
        </div>
        <div class="page-break"></div>
"""

weeks_data = [
    {
        "week_num": "1",
        "week_dates": "May 18, 2026 -- May 22, 2026",
        "week_hours": "15",
        "week_topic": "Requirements Analysis and Environment Setup",
        "week_title": "Requirements Analysis, Environment Setup, and Subsystem Planning",
        "review_assessment": "Evaluated the database design and validated SQLite relational schema indexing.",
        "review_status": "Verified unique index constraints on user/movie ID columns to optimize query speeds.",
        "rows": [
            ("Week 1, Day 1 \\newline (May 18, 2026)", "3", "Cloned the workspace repository containing the three git submodules. Analyzed repository architecture, configured git paths, initialized a Python 3.10 virtual environment, and mapped out dependency requirements for the three subsystems."),
            ("Week 1, Day 2 \\newline (May 19, 2026)", "3", "Set up local Python development environment. Installed required framework packages including FastAPI, Uvicorn, SQLite3, and Pytest. Structured the directory layout for backend services and static frontends, ensuring modular Separation of Concerns."),
            ("Week 1, Day 3 \\newline (May 20, 2026)", "3", "Studied the requirements and mathematical foundations of all three modules. Formulated specifications for regular-expression NLP matching, collaborative filtering via matrix factorization, content-based recommendation via cosine similarity, and minimax game theory."),
            ("Week 1, Day 4 \\newline (May 21, 2026)", "3", "Designed the database schema in SQLite for the Movie Recommendation System. Configured tables for movies, users, and ratings. Coded a database adapter in database.py and initialized it with mock movie and user ratings data for early functional testing."),
            ("Week 1, Day 5 \\newline (May 22, 2026)", "3", "Analyzed database connection methods and prepared schema diagrams for the recommendation model. Formulated the mathematical integration strategy for aligning content-based user profile vectors with FunkSVD latent factors.")
        ]
    },
    {
        "week_num": "2",
        "week_dates": "May 25, 2026 -- May 29, 2026",
        "week_hours": "16",
        "week_topic": "Rule-Based Chatbot Subsystem Development",
        "week_title": "Rule-Based Chatbot Subsystem Development",
        "review_assessment": "Tested regex patterns and checked name capture group slot-filling functions in chatbot.py.",
        "review_status": "Configured randomized fallback response arrays in intents.json to handle unmatched inputs.",
        "rows": [
            ("Week 2, Day 1 \\newline (May 25, 2026)", "3", "Commenced coding the Rule-Based Chatbot. Created intents.json to catalog conversational intents, regular expression patterns with capture groups, and text response templates. Coded the text normalizer in chatbot.py to sanitize user input by handling case folding, stripping punctuation, and cleaning whitespace."),
            ("Week 2, Day 2 \\newline (May 26, 2026)", "4", "Programmed the Intent Classifier and Slot Filler in Python. Wrote logic to dynamically compile regular expressions from intents.json, match input sequences, and extract variables from named capture groups (such as names and locations) to fill context slots."),
            ("Week 2, Day 3 \\newline (May 27, 2026)", "3", "Designed and integrated the stateful Session Manager within chatbot.py. Created a context dictionary mapped to distinct user session IDs, allowing the chatbot to maintain conversational state and context-aware responses (such as addressing users by their captured names)."),
            ("Week 2, Day 4 \\newline (May 28, 2026)", "3", "Developed the web interface for the chatbot using HTML5, vanilla CSS, and JavaScript. Designed a responsive chat widget with glassmorphism styling. Ported the regex classification and slot-filling logic into app.js to run client-side."),
            ("Week 2, Day 5 \\newline (May 29, 2026)", "3", "Wrote unit tests in test\\_chatbot.py using the unittest module. Verified correct behavior of normalizer functions, pattern classifiers, and session state retention. Added randomized fallback response arrays to intents.json to handle unmatched inputs.")
        ]
    },
    {
        "week_num": "3",
        "week_dates": "June 01, 2026 -- June 05, 2026",
        "week_hours": "16",
        "week_topic": "Movie Recommendation Subsystem Development",
        "week_title": "Movie Recommendation System Subsystem Development",
        "review_assessment": "Scrutinized the FunkSVD rating prediction scaling and rating convergence constraints.",
        "review_status": "Developed min-max normalization logic in recommender.py to scale SVD scores to 0-to-1 bounds.",
        "rows": [
            ("Week 3, Day 1 \\newline (June 01, 2026)", "3", "Started the Recommendation System codebase. Programmed the Content-Based Filtering algorithm in recommender.py. Coded the logic to compute user profile vectors from historical movie ratings, centering the rating scores around a 2.5 baseline."),
            ("Week 3, Day 2 \\newline (June 02, 2026)", "3", "Developed the Cosine Similarity metric to compare user profile vectors against movie genre multi-hot vectors. Coded the mathematical formula utilizing dot products divided by L2 norms. Verified similarity outputs using sample vector pairs."),
            ("Week 3, Day 3 \\newline (June 03, 2026)", "4", "Programmed the Collaborative Filtering engine using FunkSVD matrix factorization. Coded the Stochastic Gradient Descent (SGD) training loop to decompose the user-movie rating matrix into user-latent ($P$) and movie-latent ($Q$) matrices, applying $L_2$ regularization to control overfitting."),
            ("Week 3, Day 4 \\newline (June 04, 2026)", "3", "Created the hybrid recommendation blender in recommender.py. Blended SVD scores and Content-Based scores using a weighting coefficient of 0.6. Built FastAPI API endpoints in backend/main.py to serve recommendations to the frontend client."),
            ("Week 3, Day 5 \\newline (June 05, 2026)", "3", "Designed the CineMatch Dashboard frontend using HTML, CSS, and vanilla JS. Programmed dynamic movie card rendering and direct user rating submittals that trigger model updates. Configured training testing modules in tests/test\\_recommender.py to validate SVD model weights convergence.")
        ]
    },
    {
        "week_num": "4",
        "week_dates": "June 08, 2026 -- June 12, 2026",
        "week_hours": "16",
        "week_topic": "Tic-Tac-Toe AI Subsystem Development",
        "week_title": "Unbeatable Tic-Tac-Toe AI Subsystem Development",
        "review_assessment": "Audited minimax depth-discounted values and early game response latency.",
        "review_status": "Pre-seeded the transposition cache with empty-board states to achieve 0ms initial moves computation.",
        "rows": [
            ("Week 4, Day 1 \\newline (June 08, 2026)", "3", "Started development of the Tic-Tac-Toe AI. Defined the board representation using a 9-element array and set up game endpoints. Coded the frontend board layout and interactive grid styling, complete with state animations."),
            ("Week 4, Day 2 \\newline (June 09, 2026)", "3", "Coded the core recursive Minimax decision tree algorithm in minimax.py. Implemented depth-discounted utilities, assigning +10 minus depth for AI wins (rewarding faster victories) and -10 plus depth for human wins (delaying losses)."),
            ("Week 4, Day 3 \\newline (June 10, 2026)", "3", "Added Alpha-Beta Pruning optimization to the Minimax search tree. Implemented pruning bounds checks where recursion halts if the beta value drops below or matches the alpha value. Tested the performance improvement in state evaluations."),
            ("Week 4, Day 4 \\newline (June 11, 2026)", "4", "Integrated a Fail-Soft Transposition Cache in the minimax solver. Developed key hashing to store evaluated board states. Programmed depth-neutral normalization for cached scores, preventing depth-discounted values from polluting other branches."),
            ("Week 4, Day 5 \\newline (June 12, 2026)", "3", "Created verify\\_unbeatable.py to simulate all 255,168 possible game state sequences, validating that the AI never loses a game. Optimized initial moves lookup by seeding the transposition cache with empty-board and single-move evaluations.")
        ]
    },
    {
        "week_num": "5",
        "week_dates": "June 15, 2026 -- June 19, 2026",
        "week_hours": "16",
        "week_topic": "Subsystem Integration and Testing",
        "week_title": "Subsystem Integration, Testing, and Code Profiling",
        "review_assessment": "Inspected codebase documentation, docstring mathematical derivations, and integration builds.",
        "review_status": "Documented FunkSVD gradient update steps and Tic-Tac-Toe state space proofs in docstrings.",
        "rows": [
            ("Week 5, Day 1 \\newline (June 15, 2026)", "3", "Commenced system integration. Combined the Rule-Based Chatbot, CineMatch Movie Recommendation System, and Tic-Tac-Toe AI into a unified monorepo. Consolidated project dependencies into a root requirements.txt and organized static routing."),
            ("Week 5, Day 2 \\newline (June 16, 2026)", "3", "Wrote comprehensive integration and end-to-end regression tests using Pytest. Created assertions for chatbot intent classification, SQLite database CRUD operations, SVD recommender training loops, and Minimax solver accuracy."),
            ("Week 5, Day 3 \\newline (June 17, 2026)", "3", "Conducted performance profiling across the unified application. Used Python cProfile to measure API response times and verify transposition cache hits. Analyzed SQLite connection pool size and optimized DB query paths."),
            ("Week 5, Day 4 \\newline (June 18, 2026)", "4", "Finalized technical documentation and structural project reports. Drafted architectural system flows, outlined mathematical formulations (SVD updates, Minimax equations), and organized test coverage summaries."),
            ("Week 5, Day 5 \\newline (June 19, 2026)", "3", "Finalized the repository integration, cleaned up temporary debug logs, and verified the final build. Documented the system architectures, mathematical formulas (such as SGD parameter updates and Minimax recursion bounds), and testing coverage in the project README.")
        ]
    },
    {
        "week_num": "6",
        "week_dates": "June 22, 2026 -- June 26, 2026",
        "week_hours": "16",
        "week_topic": "Deployment Preparation, Dockerization, and API Optimization",
        "week_title": "Deployment Preparation, Dockerization, and API Optimization",
        "review_assessment": "Evaluated containerization layers and SQLite transaction handling under concurrent loads.",
        "review_status": "Enabled Write-Ahead Logging (WAL) on SQLite and successfully containerized all subsystems with volume persistence.",
        "rows": [
            ("Week 6, Day 1 \\newline (June 22, 2026)", "3", "Coded a multi-stage Dockerfile for containerizing the FastAPI application. Configured separate base images for building dependencies and running the service to optimize image size."),
            ("Week 6, Day 2 \\newline (June 23, 2026)", "3", "Created a docker-compose.yml configuration. Defined network bridges and configured persistent volume mounts for the SQLite database to preserve user ratings across container restarts."),
            ("Week 6, Day 3 \\newline (June 24, 2026)", "3", "Optimized SQLite performance under concurrent write operations. Configured SQLite transaction settings in database.py, enabling Write-Ahead Logging (WAL) mode and synchronous-normal parameters."),
            ("Week 6, Day 4 \\newline (June 25, 2026)", "4", "Coded response caching logic for the movie recommendation endpoints. Implemented memory-based caching inside FastAPI to return similarity results for repeated requests instantly, avoiding database hits."),
            ("Week 6, Day 5 \\newline (June 26, 2026)", "3", "Developed performance benchmarking scripts using Locust. Simulated concurrent API requests to measure response throughput and confirm sub-second recommendations retrieval under heavy loads.")
        ]
    },
    {
        "week_num": "7",
        "week_dates": "June 29, 2026 -- July 03, 2026",
        "week_hours": "16",
        "week_topic": "Advanced Model Optimization and Fine-Tuning",
        "week_title": "Advanced Model Optimization and Fine-Tuning",
        "review_assessment": "Evaluated recommendation vector embeddings and Tic-Tac-Toe heuristic response latency.",
        "review_status": "Integrated latent vector PCA projections and optimized SVD hyperparameters via grid search validation.",
        "rows": [
            ("Week 7, Day 1 \\newline (June 29, 2026)", "3", "Programmed an online Stochastic Gradient Descent (SGD) training scheduler. Coded background retraining triggers in main.py that recalculate FunkSVD matrices once a threshold of 50 new ratings is reached."),
            ("Week 7, Day 2 \\newline (June 30, 2026)", "3", "Implemented learning rate decay (learning rate annealing) inside the FunkSVD training class in recommender.py. Programmed exponential learning rate updates to stabilize gradient convergence."),
            ("Week 7, Day 3 \\newline (July 01, 2026)", "3", "Developed visualization tools for movie embeddings. Programmed a script using Principal Component Analysis (PCA) to project the 10-dimensional latent factors into a 2D space to verify embedding separation."),
            ("Week 7, Day 4 \\newline (July 02, 2026)", "4", "Integrated heuristic enhancements in the Tic-Tac-Toe AI minimax engine. Added center-control and corner-priority evaluations to optimize early-turn move decisions without relying on deep recursive path calculation."),
            ("Week 7, Day 5 \\newline (July 03, 2026)", "3", "Coded hyperparameter validation scripts using K-Fold cross-validation. Optimized regularization factors ($\\lambda$) and learning rates ($\\gamma$) to improve recommendation accuracy and reduce Mean Squared Error (MSE).")
        ]
    },
    {
        "week_num": "8",
        "week_dates": "July 06, 2026 -- July 10, 2026",
        "week_hours": "16",
        "week_topic": "Security Audits, Quality Assurance, and Final Portfolio Compilation",
        "week_title": "Security Audits, Quality Assurance, and Final Portfolio Compilation",
        "review_assessment": "Evaluated system security configurations and verified overall regression test suite coverage.",
        "review_status": "Enabled CORS security middleware, resolved styling issues via Black, and generated final project slides.",
        "rows": [
            ("Week 8, Day 1 \\newline (July 06, 2026)", "3", "Conducted static code analysis and security auditing. Configured Flake8 and Bandit packages to scan the Python codebases for formatting issues and vulnerabilities, fixing identified stylistic bugs."),
            ("Week 8, Day 2 \\newline (July 07, 2026)", "3", "Implemented CORS (Cross-Origin Resource Sharing) middleware configurations in FastAPI. Secured API routes to only allow verified domains to query recommendation and game tree states."),
            ("Week 8, Day 3 \\newline (July 08, 2026)", "3", "Authored comprehensive API developer documentation. Documented input/output schemas for recommendation, chatbot, and game tree endpoints, and compiled a deployment runbook."),
            ("Week 8, Day 4 \\newline (July 09, 2026)", "4", "Prepared presentation slide decks for the final internship review evaluation. Outlined project architectures, mathematical formulations (SVD parameters, Minimax prunings), and performance benchmarks."),
            ("Week 8, Day 5 \\newline (July 10, 2026)", "3", "Run final integration tests on the unified repository. Verified that all Pytest packages passed, generated testing coverage reports, cleared build cache files, and finalized the internship deliverables portfolio.")
        ]
    }
]

def generate_weekly_files():
    # Set CWD to script directory to prevent polluting parent directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if script_dir:
        os.chdir(script_dir)

    # 1. Generate individual diaries
    for week in weeks_data:
        # Format rows for latex
        row_strings = []
        for row in week["rows"]:
            row_str = f"    {row[0]} & {row[1]} & {row[2]} \\\\"
            row_strings.append(row_str)
        table_rows = "\n    \\addlinespace\n".join(row_strings)

        # Fill template using simple replacements
        content = latex_template
        content = content.replace("__WEEK_NUM__", week["week_num"])
        content = content.replace("__WEEK_DATES__", week["week_dates"])
        content = content.replace("__WEEK_HOURS__", week["week_hours"])
        content = content.replace("__WEEK_TOPIC__", week["week_topic"])
        content = content.replace("__WEEK_TITLE__", week["week_title"])
        content = content.replace("__TABLE_ROWS__", table_rows)
        content = content.replace("__REVIEW_ASSESSMENT__", week["review_assessment"])
        content = content.replace("__REVIEW_STATUS__", week["review_status"])

        filename = f"week{week['week_num']}_logbook.tex"
        with open(filename, "w") as f:
            f.write(content)

        # Compile to PDF
        for _ in range(2):
            subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", filename],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

    # 2. Generate consolidated LaTeX file
    consolidated_weeks_latex = []
    for week in weeks_data:
        row_strings = []
        for row in week["rows"]:
            row_str = f"    {row[0]} & {row[1]} & {row[2]} \\\\"
            row_strings.append(row_str)
        table_rows = "\n    \\addlinespace\n".join(row_strings)

        block = consolidated_week_block_latex
        block = block.replace("__WEEK_NUM__", week["week_num"])
        block = block.replace("__WEEK_TITLE__", week["week_title"])
        block = block.replace("__TABLE_ROWS__", table_rows)
        block = block.replace("__REVIEW_ASSESSMENT__", week["review_assessment"])
        block = block.replace("__REVIEW_STATUS__", week["review_status"])
        consolidated_weeks_latex.append(block)

    weeks_content_latex = "\n".join(consolidated_weeks_latex)
    consolidated_latex = consolidated_latex_template.replace("__WEEKS_CONTENT__", weeks_content_latex)
    
    with open("weekly_progress_logbook.tex", "w") as f:
        f.write(consolidated_latex)

    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "weekly_progress_logbook.tex"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

    # 3. Generate consolidated HTML file
    consolidated_weeks_html = []
    for week in weeks_data:
        row_strings = []
        for row in week["rows"]:
            # Convert LaTeX formatting to HTML for dates
            date_html = row[0].replace(r"\\newline", "<br>").replace(r"\newline", "<br>").replace("(", "<small>").replace(")", "</small>")
            row_str = f"""                    <tr>
                        <td class="date-col">{date_html}</td>
                        <td class="hours-col">{row[1]}</td>
                        <td class="tasks-col">{row[2]}</td>
                    </tr>"""
            row_strings.append(row_str)
        table_rows = "\n".join(row_strings)

        block = consolidated_week_block_html
        block = block.replace("__WEEK_NUM__", week["week_num"])
        block = block.replace("__WEEK_TITLE__", week["week_title"])
        block = block.replace("__TABLE_ROWS__", table_rows)
        block = block.replace("__REVIEW_ASSESSMENT__", week["review_assessment"])
        block = block.replace("__REVIEW_STATUS__", week["review_status"])
        consolidated_weeks_html.append(block)

    weeks_content_html = "\n".join(consolidated_weeks_html)
    consolidated_html = consolidated_html_template.replace("__WEEKS_CONTENT__", weeks_content_html)

    with open("weekly_progress_logbook.html", "w") as f:
        f.write(consolidated_html)

    # Clean up intermediate files (.aux, .log, .out, etc.)
    exts_to_clean = [".aux", ".log", ".out", ".toc", ".synctex.gz"]
    for file in os.listdir("."):
        name, ext = os.path.splitext(file)
        if ext in exts_to_clean:
            if name.startswith("week") or name == "weekly_progress_logbook":
                try:
                    os.remove(file)
                except Exception:
                    pass

if __name__ == "__main__":
    generate_weekly_files()
    print("Done generating and compiling all files!")
