function Header() {
    return (
        <header
            style={{
                background: "#FFFFFF",
                borderBottom: "1px solid #E5E7EB",
                padding: "24px 40px",
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                position: "sticky",
                top: 0,
                zIndex: 1000
            }}
        >
            <div>
                <h1
                    style={{
                        margin: 0,
                        fontSize: "30px",
                        fontWeight: "700",
                        color: "#0F172A"
                    }}
                >
                    Atlas Nexus AI
                </h1>

                <p
                    style={{
                        marginTop: "6px",
                        color: "#64748B",
                        fontSize: "14px"
                    }}
                >
                    Executive Intelligence Platform
                </p>
            </div>

            <div
                style={{
                    display: "flex",
                    gap: "16px",
                    alignItems: "center"
                }}
            >
                <div
                    style={{
                        background: "#EFF6FF",
                        color: "#2563EB",
                        padding: "8px 16px",
                        borderRadius: "999px",
                        fontWeight: "600",
                        fontSize: "14px"
                    }}
                >
                    Azure AI Foundry
                </div>

                <div
                    style={{
                        background: "#ECFDF5",
                        color: "#10B981",
                        padding: "8px 16px",
                        borderRadius: "999px",
                        fontWeight: "600",
                        fontSize: "14px"
                    }}
                >
                    System Healthy
                </div>
            </div>
        </header>
    );
}

export default Header;