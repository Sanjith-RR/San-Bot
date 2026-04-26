import { useState } from "react";

const phases = [
  {
    id: 1,
    label: "PHASE 01",
    title: "Agentic AI",
    subtitle: "Local Intelligence Layer",
    status: "active",
    color: "#00ff9d",
    items: [
      { done: false, text: "Set up Python project structure" },
      { done: false, text: "Install Whisper STT + test microphone" },
      { done: false, text: "Connect Groq API (llama-3.3-70b)" },
      { done: false, text: "Implement OS control tools" },
      { done: false, text: "Add wake word detection" },
      { done: false, text: "Wire edge-tts voice output" },
      { done: false, text: "Test full voice loop end-to-end" },
      { done: false, text: "Add web search tool" },
      { done: false, text: "Expose as local HTTP API (for Phase 2)" },
    ],
    tech: ["Python", "Groq", "Whisper", "edge-tts", "pyautogui"],
    feeds: "Provides ESP32 command API + AI intelligence for Phase 2",
  },
  {
    id: 2,
    label: "PHASE 02",
    title: "RC Car",
    subtitle: "Hardware + Mobile Control",
    status: "upcoming",
    color: "#00c2ff",
    items: [
      { done: false, text: "Buy ESP32 + servo + motor driver + chassis" },
      { done: false, text: "Flash ESP32 firmware (Wi-Fi AP mode)" },
      { done: false, text: "Build REST API on ESP32 for motor control" },
      { done: false, text: "Build React Native mobile app" },
      { done: false, text: "Joystick UI → send commands to ESP32" },
      { done: false, text: "Integrate Phase 1 Neko → voice control car" },
    ],
    tech: ["ESP32", "C++", "React Native", "Wi-Fi", "REST"],
    feeds: "Chassis + connectivity foundation for autonomous Phase 3",
  },
  {
    id: 3,
    label: "PHASE 03",
    title: "Autonomy",
    subtitle: "Computer Vision + Self-Driving",
    status: "upcoming",
    color: "#ff6b35",
    items: [
      { done: false, text: "Add ESP32-CAM module to car" },
      { done: false, text: "Stream video feed to laptop" },
      { done: false, text: "Object detection with YOLOv8 (lightweight)" },
      { done: false, text: "Obstacle avoidance logic" },
      { done: false, text: "Lane / path following" },
      { done: false, text: "AI-controlled driving via Neko" },
    ],
    tech: ["ESP32-CAM", "OpenCV", "YOLOv8", "Python", "WebSockets"],
    feeds: "Your CV + embedded AI portfolio piece",
  },
  {
    id: 4,
    label: "PHASE 04",
    title: "CyberSec",
    subtitle: "80/20 Security Mastery",
    status: "upcoming",
    color: "#bf5fff",
    items: [
      { done: false, text: "Networking fundamentals (TCP/IP, HTTP, DNS)" },
      { done: false, text: "OWASP Top 10 — web vulnerabilities" },
      { done: false, text: "CTF challenges (HackTheBox / TryHackMe)" },
      { done: false, text: "Burp Suite proficiency" },
      { done: false, text: "Secure your own ESP32/Neko stack" },
      { done: false, text: "Basic pen testing methodology" },
    ],
    tech: ["Kali Linux", "Burp Suite", "Wireshark", "Nmap", "Metasploit"],
    feeds: "Security layer across all your projects",
  },
];

const techColors = {
  Python: "#3572A5", Groq: "#00ff9d", Whisper: "#f7931e",
  "edge-tts": "#00c2ff", pyautogui: "#ffd700",
  ESP32: "#e74c3c", "C++": "#f34b7d", "React Native": "#61dafb",
  "Wi-Fi": "#00c2ff", REST: "#ff6b35",
  "ESP32-CAM": "#e74c3c", OpenCV: "#5c9bd6", YOLOv8: "#ff6b35",
  WebSockets: "#00ff9d", "Kali Linux": "#557c94",
  "Burp Suite": "#ff6b35", Wireshark: "#1679a7",
  Nmap: "#ffd700", Metasploit: "#bf5fff",
};

export default function Roadmap() {
  const [checks, setChecks] = useState(() =>
    Object.fromEntries(
      phases.flatMap(p => p.items.map((_, i) => [`${p.id}-${i}`, false]))
    )
  );
  const [expanded, setExpanded] = useState(1);

  const toggle = (key) => setChecks(c => ({ ...c, [key]: !c[key] }));

  const progress = (phase) => {
    const keys = phase.items.map((_, i) => `${phase.id}-${i}`);
    const done = keys.filter(k => checks[k]).length;
    return Math.round((done / keys.length) * 100);
  };

  return (
    <div style={{
      minHeight: "100vh",
      background: "#080b10",
      fontFamily: "'DM Mono', 'Courier New', monospace",
      color: "#e0e0e0",
      padding: "2rem",
    }}>
      {/* Header */}
      <div style={{ textAlign: "center", marginBottom: "3rem" }}>
        <div style={{ fontSize: "0.7rem", letterSpacing: "0.4em", color: "#444", marginBottom: "0.5rem" }}>
          GRAND STRATEGY · 2025–2028
        </div>
        <h1 style={{
          fontSize: "clamp(1.8rem, 4vw, 3rem)",
          fontWeight: 700,
          margin: 0,
          background: "linear-gradient(90deg, #00ff9d, #00c2ff)",
          WebkitBackgroundClip: "text",
          WebkitTextFillColor: "transparent",
          letterSpacing: "0.05em",
        }}>
          SAN'S ENGINEERING ROADMAP
        </h1>
        <div style={{ fontSize: "0.75rem", color: "#555", marginTop: "0.5rem", letterSpacing: "0.2em" }}>
          PHASE 1 ACTIVE · GROQ + WHISPER + WINDOWS
        </div>
      </div>

      {/* Phase cards */}
      <div style={{ maxWidth: "860px", margin: "0 auto", display: "flex", flexDirection: "column", gap: "1rem" }}>
        {phases.map((phase) => {
          const pct = progress(phase);
          const isOpen = expanded === phase.id;

          return (
            <div key={phase.id} style={{
              border: `1px solid ${isOpen ? phase.color + "60" : "#1a1f28"}`,
              borderRadius: "8px",
              background: isOpen ? "#0d1117" : "#090c12",
              overflow: "hidden",
              transition: "all 0.2s ease",
            }}>
              {/* Card header */}
              <div
                onClick={() => setExpanded(isOpen ? null : phase.id)}
                style={{
                  display: "flex", alignItems: "center", gap: "1.2rem",
                  padding: "1.2rem 1.5rem", cursor: "pointer",
                  borderBottom: isOpen ? `1px solid #1a1f28` : "none",
                }}
              >
                {/* Phase number */}
                <div style={{
                  fontSize: "0.6rem", letterSpacing: "0.25em",
                  color: phase.color, minWidth: "65px", fontWeight: 700,
                }}>
                  {phase.label}
                </div>

                {/* Title block */}
                <div style={{ flex: 1 }}>
                  <div style={{ display: "flex", alignItems: "baseline", gap: "0.75rem" }}>
                    <span style={{ fontSize: "1.1rem", fontWeight: 700, color: "#fff" }}>
                      {phase.title}
                    </span>
                    <span style={{ fontSize: "0.7rem", color: "#555", letterSpacing: "0.1em" }}>
                      {phase.subtitle}
                    </span>
                  </div>
                </div>

                {/* Progress bar */}
                <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", minWidth: "140px" }}>
                  <div style={{
                    flex: 1, height: "3px", background: "#1a1f28", borderRadius: "2px", overflow: "hidden"
                  }}>
                    <div style={{
                      width: `${pct}%`, height: "100%",
                      background: phase.color,
                      transition: "width 0.4s ease",
                    }} />
                  </div>
                  <span style={{ fontSize: "0.65rem", color: phase.color, minWidth: "32px", textAlign: "right" }}>
                    {pct}%
                  </span>
                </div>

                {/* Status badge */}
                <div style={{
                  fontSize: "0.6rem", letterSpacing: "0.15em", fontWeight: 700,
                  color: phase.status === "active" ? phase.color : "#333",
                  border: `1px solid ${phase.status === "active" ? phase.color + "80" : "#222"}`,
                  padding: "2px 8px", borderRadius: "3px",
                  background: phase.status === "active" ? phase.color + "15" : "transparent",
                }}>
                  {phase.status === "active" ? "● ACTIVE" : "UPCOMING"}
                </div>

                <span style={{ color: "#444", fontSize: "0.8rem" }}>{isOpen ? "▲" : "▼"}</span>
              </div>

              {/* Expanded content */}
              {isOpen && (
                <div style={{ padding: "1.5rem", display: "grid", gridTemplateColumns: "1fr 1fr", gap: "1.5rem" }}>
                  {/* Checklist */}
                  <div>
                    <div style={{ fontSize: "0.6rem", letterSpacing: "0.3em", color: "#555", marginBottom: "0.75rem" }}>
                      MILESTONES
                    </div>
                    {phase.items.map((item, i) => {
                      const key = `${phase.id}-${i}`;
                      const done = checks[key];
                      return (
                        <div
                          key={i}
                          onClick={() => toggle(key)}
                          style={{
                            display: "flex", alignItems: "flex-start", gap: "0.6rem",
                            padding: "0.4rem 0", cursor: "pointer",
                            borderBottom: "1px solid #0f1318",
                          }}
                        >
                          <div style={{
                            width: "14px", height: "14px", marginTop: "2px",
                            border: `1px solid ${done ? phase.color : "#333"}`,
                            borderRadius: "2px", flexShrink: 0,
                            background: done ? phase.color + "30" : "transparent",
                            display: "flex", alignItems: "center", justifyContent: "center",
                            fontSize: "9px", color: phase.color,
                          }}>
                            {done ? "✓" : ""}
                          </div>
                          <span style={{
                            fontSize: "0.75rem",
                            color: done ? "#555" : "#ccc",
                            textDecoration: done ? "line-through" : "none",
                          }}>
                            {item.text}
                          </span>
                        </div>
                      );
                    })}
                  </div>

                  {/* Right panel */}
                  <div>
                    {/* Tech stack */}
                    <div style={{ fontSize: "0.6rem", letterSpacing: "0.3em", color: "#555", marginBottom: "0.75rem" }}>
                      TECH STACK
                    </div>
                    <div style={{ display: "flex", flexWrap: "wrap", gap: "0.4rem", marginBottom: "1.5rem" }}>
                      {phase.tech.map(t => (
                        <span key={t} style={{
                          fontSize: "0.65rem", padding: "3px 8px", borderRadius: "3px",
                          border: `1px solid ${(techColors[t] || "#555") + "60"}`,
                          color: techColors[t] || "#999",
                          background: (techColors[t] || "#555") + "12",
                        }}>{t}</span>
                      ))}
                    </div>

                    {/* Feeds next */}
                    <div style={{
                      background: "#0a0f15",
                      border: `1px solid ${phase.color}25`,
                      borderLeft: `3px solid ${phase.color}`,
                      borderRadius: "4px",
                      padding: "0.75rem 1rem",
                    }}>
                      <div style={{ fontSize: "0.6rem", letterSpacing: "0.25em", color: "#444", marginBottom: "0.3rem" }}>
                        FEEDS NEXT PHASE
                      </div>
                      <div style={{ fontSize: "0.72rem", color: "#888", lineHeight: 1.5 }}>
                        {phase.feeds}
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>

      <div style={{ textAlign: "center", marginTop: "3rem", fontSize: "0.6rem", color: "#2a2f38", letterSpacing: "0.3em" }}>
        FINLAND TARGET · 2028 · TAMPERE UNIVERSITY
      </div>
    </div>
  );
}
