import streamlit as st
import json
import os
from data.case_studies import CASE_STUDIES, DOMAINS

# ------------------------------------------------------------------
# app.py
# FAR/CAS Interview Simulator
# Purpose: Active recall practice using 25 case studies
# graded by Claude against strong answer frameworks
# Uses Anthropic API for answer evaluation
# ------------------------------------------------------------------

st.set_page_config(
    page_title="FAR/CAS Interview Simulator",
    page_icon="🏛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------------
# SESSION STATE
# ------------------------------------------------------------------

if 'scores' not in st.session_state:
    st.session_state.scores = {}
if 'attempts' not in st.session_state:
    st.session_state.attempts = {}
if 'current_case' not in st.session_state:
    st.session_state.current_case = None
if 'show_feedback' not in st.session_state:
    st.session_state.show_feedback = False
if 'feedback_text' not in st.session_state:
    st.session_state.feedback_text = ''
if 'user_answer' not in st.session_state:
    st.session_state.user_answer = ''

# ------------------------------------------------------------------
# GRADING FUNCTION — Anthropic API
# ------------------------------------------------------------------

def grade_answer(scenario, user_answer, key_points,
                 far_framework, far_citations):
    import anthropic
    import os

    key_points_text = '\n'.join(
        f'- {pt}' for pt in key_points)

    prompt = f"""You are a senior government contracting compliance
expert grading an interview answer for a Director of Finance role.

SCENARIO:
{scenario}

FAR/CAS CITATIONS: {', '.join(far_citations)}

KEY POINTS A STRONG ANSWER SHOULD COVER:
{key_points_text}

STRONG ANSWER FRAMEWORK:
{far_framework}

CANDIDATE'S ANSWER:
{user_answer}

Grade this answer and provide feedback in this exact JSON format:
{{
    "score": <integer 0-100>,
    "grade": "<A/B/C/D/F>",
    "points_covered": ["<point 1>", "<point 2>"],
    "points_missed": ["<point 1>", "<point 2>"],
    "citations_mentioned": ["<citation 1>"],
    "citations_missed": ["<citation 1>"],
    "strengths": "<2-3 sentences on what was strong>",
    "improvements": "<2-3 sentences on what to add>",
    "interview_verdict": "<Would hire/Strong maybe/Needs work/Not ready>"
}}

Be specific about which FAR/CAS citations were mentioned and missed.
If the candidate mentions a citation in any form (e.g. 31.205-14 or
FAR 31.205-14 or 205-14) count it as mentioned.
Return ONLY the JSON object, no other text."""

    try:
        client = anthropic.Anthropic(
            api_key=os.environ.get("ANTHROPIC_API_KEY", "")
        )
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        text  = message.content[0].text
        clean = text.replace('```json', '').replace(
            '```', '').strip()
        return json.loads(clean)

    except Exception as e:
        return {
            "score":               0,
            "grade":               "Error",
            "points_covered":      [],
            "points_missed":       key_points[:3],
            "citations_mentioned": [],
            "citations_missed":    far_citations,
            "strengths":           "Could not evaluate — API error.",
            "improvements":        str(e),
            "interview_verdict":   "Error"
        }


    data = json.dumps({
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": prompt}]
    }).encode('utf-8')

import os
req = urllib.request.Request(
    "https://api.anthropic.com/v1/messages",
    data=data,
    headers={
        "Content-Type":      "application/json",
        "x-api-key":         os.environ.get(
                                 "ANTHROPIC_API_KEY", ""),
        "anthropic-version": "2023-06-01"
    },
    method="POST"
)

try:
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode('utf-8'))
        text = result['content'][0]['text']
        clean = text.replace('```json', '').replace(
            '```', '').strip()
        return json.loads(clean)
except Exception as e:
    return {
        "score": 0,
        "grade": "Error",
        "points_covered": [],
        "points_missed": key_points[:3],
        "citations_mentioned": [],
        "citations_missed": far_citations,
        "strengths": "Could not evaluate — API error.",
        "improvements": str(e),
        "interview_verdict": "Error"
    }


# ------------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------------

st.sidebar.markdown("## FAR/CAS Simulator")
st.sidebar.markdown("Director of Finance Interview Prep")
st.sidebar.markdown("---")

selected_domain = st.sidebar.selectbox(
    "Select Domain",
    options=["All Domains"] + DOMAINS
)

difficulty_filter = st.sidebar.selectbox(
    "Difficulty",
    options=["All", "Hard", "Medium", "Easy"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Your Progress")

total_attempted = len(st.session_state.attempts)
if total_attempted > 0:
    avg_score = sum(
        st.session_state.scores.values()
    ) / total_attempted
    st.sidebar.metric("Cases Attempted",
                      f"{total_attempted} / 25")
    st.sidebar.metric("Average Score",
                      f"{avg_score:.0f} / 100")

    domain_scores = {}
    for case_id, score in st.session_state.scores.items():
        case = next(
            (c for c in CASE_STUDIES if c['id'] == case_id),
            None
        )
        if case:
            domain = case['domain']
            if domain not in domain_scores:
                domain_scores[domain] = []
            domain_scores[domain].append(score)

    if domain_scores:
        st.sidebar.markdown("**By Domain:**")
        for domain, scores in domain_scores.items():
            avg = sum(scores) / len(scores)
            short = domain.split()[0]
            st.sidebar.caption(
                f"{short}: {avg:.0f}/100 "
                f"({len(scores)} attempts)")
else:
    st.sidebar.caption("No attempts yet — start practicing!")

if st.sidebar.button("Reset All Progress"):
    st.session_state.scores   = {}
    st.session_state.attempts = {}
    st.rerun()

# ------------------------------------------------------------------
# FILTER CASES
# ------------------------------------------------------------------

filtered_cases = CASE_STUDIES.copy()

if selected_domain != "All Domains":
    filtered_cases = [
        c for c in filtered_cases
        if c['domain'] == selected_domain
    ]

if difficulty_filter != "All":
    filtered_cases = [
        c for c in filtered_cases
        if c['difficulty'] == difficulty_filter
    ]

# ------------------------------------------------------------------
# MAIN CONTENT
# ------------------------------------------------------------------

st.title("FAR/CAS Interview Simulator")
st.caption(
    "25 case studies across 6 domains  ·  "
    "Director of Finance level  ·  "
    "AI-graded against strong answer frameworks"
)

tab1, tab2, tab3 = st.tabs([
    "Practice", "Performance Dashboard", "Reference"
])

# ------------------------------------------------------------------
# TAB 1: PRACTICE
# ------------------------------------------------------------------

with tab1:

    if not filtered_cases:
        st.warning("No cases match your filters.")
    else:
        col_select, col_info = st.columns([3, 1])

        with col_select:
            case_options = {
                f"Case {c['id']}: {c['title']} "
                f"[{c['difficulty']}] — {c['domain']}": c['id']
                for c in filtered_cases
            }
            selected_label = st.selectbox(
                "Select Case Study",
                options=list(case_options.keys())
            )
            selected_id = case_options[selected_label]

        current = next(
            c for c in CASE_STUDIES
            if c['id'] == selected_id
        )

        with col_info:
            prev_score = st.session_state.scores.get(
                selected_id)
            if prev_score is not None:
                grade_color = (
                    'green' if prev_score >= 80
                    else 'orange' if prev_score >= 60
                    else 'red'
                )
                st.metric("Previous Score",
                          f"{prev_score}/100")
            else:
                st.metric("Previous Score", "Not attempted")

        st.divider()

        # Case header
        c1, c2, c3 = st.columns(3)
        c1.markdown(f"**Domain:** {current['domain']}")
        c2.markdown(f"**Difficulty:** {current['difficulty']}")
        c3.markdown(
            f"**Citations:** "
            f"`{'` `'.join(current['far_citations'])}`"
        )

        # Scenario
        st.subheader("Scenario")
        st.info(current['scenario'])

        st.markdown(
            f"*Interview question: {current['interview_q']}*")

        st.divider()

        # Answer input
        st.subheader("Your Answer")
        st.caption(
            "Write your answer as you would in an interview. "
            "Be specific about FAR/CAS citations. "
            "Include the steps you would take."
        )

        user_answer = st.text_area(
            "Type your answer here",
            height=200,
            placeholder=(
                "Walk through your analysis step by step. "
                "Reference specific FAR/CAS sections. "
                "Explain what you would do and why..."
            ),
            key=f"answer_{selected_id}"
        )

        col_submit, col_reveal = st.columns(2)

        with col_submit:
            if st.button("Grade My Answer",
                        type="primary",
                        disabled=len(user_answer.strip()) < 20):
                if len(user_answer.strip()) < 20:
                    st.warning(
                        "Please write a more complete answer "
                        "before submitting.")
                else:
                    with st.spinner(
                        "Grading your answer against the "
                        "strong answer framework..."):
                        feedback = grade_answer(
                            current['scenario'],
                            user_answer,
                            current['key_points'],
                            current['far_framework'],
                            current['far_citations']
                        )

                    st.session_state.scores[selected_id] = (
                        feedback['score'])
                    st.session_state.attempts[selected_id] = (
                        user_answer)
                    st.session_state.feedback_text = feedback
                    st.session_state.show_feedback = True
                    st.session_state.current_case = selected_id
                    st.rerun()

        with col_reveal:
            if st.button("Reveal Framework (no grade)"):
                st.session_state.show_feedback  = False
                st.session_state.current_case   = selected_id
                st.session_state.feedback_text  = None

        # Show feedback
        if (st.session_state.show_feedback and
                st.session_state.current_case == selected_id and
                st.session_state.feedback_text):

            fb = st.session_state.feedback_text
            st.divider()
            st.subheader("Feedback")

            score = fb.get('score', 0)
            grade = fb.get('grade', 'N/A')
            verdict = fb.get('interview_verdict', '')

            score_color = (
                'green' if score >= 80
                else 'orange' if score >= 60
                else 'red'
            )

            m1, m2, m3 = st.columns(3)
            m1.metric("Score",    f"{score} / 100")
            m2.metric("Grade",    grade)
            m3.metric("Verdict",  verdict)

            col_good, col_miss = st.columns(2)

            with col_good:
                st.markdown("**Points Covered**")
                for pt in fb.get('points_covered', []):
                    st.success(f"✓ {pt}")

                st.markdown("**Citations Mentioned**")
                for cit in fb.get('citations_mentioned', []):
                    st.success(f"✓ {cit}")

            with col_miss:
                st.markdown("**Points Missed**")
                for pt in fb.get('points_missed', []):
                    st.error(f"✗ {pt}")

                st.markdown("**Citations Missed**")
                for cit in fb.get('citations_missed', []):
                    st.error(f"✗ {cit}")

            st.markdown("**Strengths**")
            st.write(fb.get('strengths', ''))

            st.markdown("**Areas to Improve**")
            st.write(fb.get('improvements', ''))

        # Always show framework option
        if (st.session_state.current_case == selected_id):
            with st.expander(
                "View Strong Answer Framework and Key Points"
            ):
                st.markdown("**FAR/CAS Framework:**")
                st.info(current['far_framework'])

                st.markdown("**All Key Points:**")
                for pt in current['key_points']:
                    st.write(f"• {pt}")

# ------------------------------------------------------------------
# TAB 2: PERFORMANCE DASHBOARD
# ------------------------------------------------------------------

with tab2:
    st.subheader("Performance Dashboard")

    if not st.session_state.scores:
        st.info(
            "No attempts yet. Complete some case studies "
            "in the Practice tab to see your performance."
        )
    else:
        import pandas as pd
        import plotly.express as px
        import plotly.graph_objects as go

        # Build performance dataframe
        perf_rows = []
        for case_id, score in st.session_state.scores.items():
            case = next(
                (c for c in CASE_STUDIES
                 if c['id'] == case_id), None)
            if case:
                perf_rows.append({
                    'Case':       case['title'],
                    'Domain':     case['domain'],
                    'Difficulty': case['difficulty'],
                    'Score':      score,
                    'Grade': (
                        'A' if score >= 90 else
                        'B' if score >= 80 else
                        'C' if score >= 70 else
                        'D' if score >= 60 else 'F'
                    )
                })

        perf_df = pd.DataFrame(perf_rows)

        # Summary metrics
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Cases Attempted",
                  f"{len(perf_df)} / 25")
        c2.metric("Average Score",
                  f"{perf_df['Score'].mean():.0f}")
        c3.metric("Highest Score",
                  f"{perf_df['Score'].max()}")
        c4.metric("Lowest Score",
                  f"{perf_df['Score'].min()}")

        st.divider()

        col_left, col_right = st.columns(2)

        with col_left:
            st.subheader("Score by Domain")
            domain_avg = (
                perf_df.groupby('Domain')['Score']
                .mean()
                .reset_index()
                .sort_values('Score')
            )
            fig_domain = px.bar(
                domain_avg,
                x='Score',
                y='Domain',
                orientation='h',
                color='Score',
                color_continuous_scale='RdYlGn',
                range_color=[0, 100],
                text=domain_avg['Score'].apply(
                    lambda x: f'{x:.0f}')
            )
            fig_domain.add_vline(
                x=80,
                line_dash='dash',
                line_color='green',
                annotation_text='Target 80'
            )
            fig_domain.update_traces(textposition='outside')
            fig_domain.update_layout(
                height=320,
                margin=dict(l=10, r=10, t=10, b=10),
                coloraxis_showscale=False
            )
            st.plotly_chart(fig_domain, width='stretch')

        with col_right:
            st.subheader("Score Distribution")
            fig_hist = px.histogram(
                perf_df,
                x='Score',
                nbins=10,
                color_discrete_sequence=['#1A7A6E']
            )
            fig_hist.add_vline(
                x=80,
                line_dash='dash',
                line_color='green',
                annotation_text='Target'
            )
            fig_hist.update_layout(
                height=320,
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_hist, width='stretch')

        st.subheader("Case-Level Results")
        st.dataframe(
            perf_df.sort_values('Score'),
            hide_index=True,
            width='stretch'
        )

# ------------------------------------------------------------------
# TAB 3: REFERENCE
# ------------------------------------------------------------------

with tab3:
    st.subheader("FAR/CAS Quick Reference")

    ref_domain = st.selectbox(
        "Filter by domain",
        options=["All"] + DOMAINS,
        key="ref_filter"
    )

    ref_cases = (
        CASE_STUDIES if ref_domain == "All"
        else [c for c in CASE_STUDIES
              if c['domain'] == ref_domain]
    )

    for case in ref_cases:
        with st.expander(
            f"Case {case['id']}: {case['title']} — "
            f"`{'` `'.join(case['far_citations'])}`"
        ):
            col_a, col_b = st.columns([1, 1])

            with col_a:
                st.markdown("**Key Points**")
                for pt in case['key_points']:
                    st.write(f"• {pt}")

            with col_b:
                st.markdown("**Strong Answer Framework**")
                st.info(case['far_framework'])

                st.markdown("**Interview Question**")
                st.caption(case['interview_q'])
