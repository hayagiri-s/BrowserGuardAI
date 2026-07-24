import pandas as pd
import streamlit as st
import plotly.express as px

from browser.browser_detector import BrowserDetector
from browser.history_extractor import HistoryExtractor
from browser.history_parser import HistoryParser
from forensic.timeline import Timeline
from forensic.session import SessionReconstructor
from forensic.download_scanner import DownloadScanner
from ai.model import BrowserAI
import json


def highlight_danger(row):

    if row["Danger"] == "Safe":
        style = "background-color:#d4edda; color:black;"

    elif row["Danger"] == "Dangerous":
        style = "background-color:#f8d7da; color:black;"

    else:
        style = "background-color:#fff3cd; color:black;"

    return [style] * len(row)

# ----------------------------
# Streamlit Configuration
# ----------------------------

st.set_page_config(
    page_title="BrowserGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ BrowserGuard AI")
st.write("AI-Powered Browser Forensics & Threat Intelligence Platform")

# ----------------------------
# Detect Browser
# ----------------------------

detector = BrowserDetector()
browsers = detector.detect()

extractor = HistoryExtractor()

chrome_path = browsers.get("Chrome")



# ----------------------------
# If Chrome Found
# ----------------------------

if chrome_path:

    copied_db = extractor.copy_history("Chrome", chrome_path)

    parser = HistoryParser(copied_db)

    history = parser.get_history()

    df = pd.DataFrame(history)

    # ==========================
    # Timeline Reconstruction
    # ==========================

    timeline = Timeline(history)

    events = timeline.get_events()

    daily = timeline.daily_activity()

    hourly = timeline.hourly_activity()

    # ==========================
    # Session Reconstruction
    # ==========================

    session = SessionReconstructor(history)
    download_scanner = DownloadScanner(copied_db)

    downloads = download_scanner.get_downloads()
    browser_ai = BrowserAI()


    prediction, confidence, report = browser_ai.analyze(df,downloads)
    search_download = st.text_input(
        "Search Downloads"
    )

    filtered_downloads = downloads

    if search_download:

        filtered_downloads = downloads[
            downloads["File Name"]
            .str.contains(
                search_download,
                case=False,
                na=False
            )
        ]

    session_df = session.reconstruct()
    summary_df = session.get_session_summary()
    summary_df["Start Time"] = pd.to_datetime(summary_df["Start Time"])
    summary_df["End Time"] = pd.to_datetime(summary_df["End Time"])
    # ==========================
    # Dashboard
    # ==========================

    st.header("Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        len(df)
    )

    col2.metric(
        "Unique Domains",
        df["domain"].nunique()
    )

    col3.metric(
        "Total Visits",
        df["visit_count"].sum()
    )

    col4.metric(
        "Latest Visit",
        df["last_visit_time"].iloc[0]
    )

    # ==========================
    # Search
    # ==========================

    st.subheader("Search")

    search = st.text_input(
        "Search Domain or Title"
    )

    filtered_df = df

    if search:

        filtered_df = df[
            df["domain"].str.contains(search, case=False, na=False)
            |
            df["title"].str.contains(search, case=False, na=False)
        ]

    # ==========================
    # History Table
    # ==========================

    st.subheader("Browser History")

    if filtered_df.empty:

        st.warning("No matching records found.")

    else:

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        # ==========================
        # Top 10 Visited Websites
        # ==========================

        st.subheader("📊 Top 10 Most Visited Websites")

        top_sites = (
            filtered_df.groupby("domain")["visit_count"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        fig = px.bar(
            top_sites,
            x="visit_count",
            y="domain",
            orientation="h",
            title="Top 10 Most Visited Websites",
            labels={
                "visit_count": "Number of Visits",
                "domain": "Website"
            },
            text="visit_count"
        )

        fig.update_layout(
            yaxis=dict(autorange="reversed"),
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # ==========================
        # Timeline Events
        # ==========================

        st.subheader("📅 Browsing Timeline")

        st.dataframe(
            events,
            use_container_width=True
        )

        # ==========================
        # Daily Activity Chart
        # ==========================

        st.subheader("📅 Daily Browsing Activity")

        daily_fig = px.line(
            daily,
            x="Date",
            y="Visits",
            markers=True,
            title="Browsing Activity by Date",
            labels={
                "Date": "Date",
                "Visits": "Number of Visits"
            }
        )

        daily_fig.update_layout(
            height=450
        )

        st.plotly_chart(
            daily_fig,
            use_container_width=True
        )

        # ==========================
        # Hourly Activity Chart
        # ==========================

        st.subheader("🕒 Hourly Browsing Activity")

        hourly_fig = px.bar(
            hourly,
            x="Hour",
            y="Visits",
            title="Browsing Activity by Hour",
            labels={
                "Hour": "Hour of Day",
                "Visits": "Number of Visits"
            },
            text="Visits"
        )

        hourly_fig.update_layout(
            height=450
        )

        st.plotly_chart(
            hourly_fig,
            use_container_width=True
        )

        # ==========================
        # Session Reconstruction
        # ==========================

        st.subheader("🌐 Browsing Session Summary")

        st.dataframe(
            summary_df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("🔍 Interactive Session Explorer")

        for _, summary in summary_df.iterrows():

            session_id = summary["Session"]

            with st.expander(
                f"📂 Session {session_id} | "
                f"{summary['Start Time']} → {summary['End Time']} | "
                f"{summary['Pages Visited']} Pages"
            ):

                selected_events = session_df[
                    session_df["Session"] == session_id
                ]

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Pages",
                    len(selected_events)
                )

                col2.metric(
                    "Domains",
                    selected_events["domain"].nunique()
                )

                col3.metric(
                    "Start",
                    summary["Start Time"].strftime("%d-%b-%Y %H:%M")
                )

                col4.metric(
                    "End",
                    summary["End Time"].strftime("%d-%b-%Y %H:%M")
                )

                st.dataframe(
                    selected_events,
                    use_container_width=True
                )
        st.subheader("📥 Download History")

        if downloads.empty:

            st.info("No downloads found.")

        else:

            search_download = st.text_input(
                "🔍 Search Downloads"
            )

            filtered_downloads = downloads

            if search_download:

                filtered_downloads = downloads[
                    downloads["File Name"].str.contains(
                        search_download,
                        case=False,
                        na=False
                    )
                ]

            # Apply styling
            styled_df = filtered_downloads.style.apply(
                highlight_danger,
                axis=1
            )

            # Show styled dataframe
            st.write(styled_df)
        st.subheader("📥 Download Statistics")

        if downloads.empty:

            total_downloads = 0
            completed = 0
            dangerous = 0
            total_size = 0

        else:

            total_downloads = len(downloads)

            completed = (
                downloads["Status"] == "Completed"
            ).sum()

            dangerous = (
                downloads["Danger"] != "Safe"
            ).sum()

            total_size = downloads["Total Size (KB)"].sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Downloads",
            total_downloads
        )

        col2.metric(
            "Completed",
            completed
        )

        col3.metric(
            "Dangerous",
            dangerous
        )

        col4.metric(
            "Total Size",
            f"{total_size/1024:.2f} MB"
        )
        # ------------------------------------------
        # AI Security Assessment
        # ------------------------------------------

        report = report.strip()

        # Remove markdown code fences if present
        if report.startswith("```json"):
            report = report.replace("```json", "", 1)

        if report.startswith("```"):
            report = report.replace("```", "", 1)

        if report.endswith("```"):
            report = report[:-3]

        report = report.strip()

        try:
            result = json.loads(report)

        except Exception:
            st.error("Gemini returned invalid JSON")
            st.code(report)
            st.stop()

        st.header("🛡 BrowserGuardAI Security Report")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Threat Level",
                result["threat_level"]
            )

        with col2:
            st.metric(
                "Risk Score",
                result["risk_score"]
            )

        st.divider()

        st.subheader("📄 Executive Summary")
        st.info(result["summary"])

        st.subheader("🌐 Suspicious Websites")

        if result["suspicious_websites"]:
            for site in result["suspicious_websites"]:
                st.warning(site)
        else:
            st.success("No suspicious websites detected.")

        st.subheader("📥 Suspicious Downloads")

        if result["suspicious_downloads"]:
            for file in result["suspicious_downloads"]:
                st.error(file)
        else:
            st.success("No suspicious downloads detected.")

        st.subheader("✅ Recommendations")

        if result["recommendations"]:
            for recommendation in result["recommendations"]:
                st.success(recommendation)
        else:
            st.info("No additional recommendations.")
else:

    st.error("Chrome browser not detected.")

