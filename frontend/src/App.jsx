import { useEffect, useState } from "react";
import { getApiHealth } from "./api/client.js";

export default function App() {
  const [status, setStatus] = useState({ state: "loading", message: "Connecting to the CampusASK backend…" });

  useEffect(() => {
    let active = true;
    getApiHealth()
      .then((data) => {
        if (active) setStatus({ state: "success", message: `${data.service} is online.` });
      })
      .catch(() => {
        if (active) setStatus({
          state: "error",
          message: "Could not connect. Make sure the FastAPI backend is running.",
        });
      });
    return () => { active = false; };
  }, []);

  return (
    <main className="page-shell">
      <nav className="topbar"><span className="brand-mark">C</span><span>CampusASK</span><span className="topbar-label">Campus Information Assistant</span></nav>
      <section className="hero">
        <p className="eyebrow">YOUR CAMPUS, ONE PLACE</p>
        <h1>Find campus information.<br /><span>Ask with confidence.</span></h1>
        <p className="intro">CampusASK is being built to help students and faculty find reliable information from campus documents and approved sources.</p>
        <div className={`status-card ${status.state}`} role="status" aria-live="polite">
          <span className="status-dot" />
          <div><strong>Backend connection</strong><p>{status.message}</p></div>
        </div>
      </section>
      <footer>CampusASK · Initial development build</footer>
    </main>
  );
}
