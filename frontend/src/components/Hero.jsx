function Hero() {
  return (
    <div
      style={{
        background:
          "linear-gradient(135deg,#0F172A,#1E293B)",
        color: "white",
        padding: "35px 40px"
      }}
    >
      <div
        style={{
          maxWidth: "1200px",
          margin: "0 auto"
        }}
      >
        <h1
          style={{
            fontSize: "56px",
            marginBottom: "15px"
          }}
        >
         AtlasNexus AI
        </h1>

        <h2
          style={{
            color: "#CBD5E1",
            fontWeight: "400"
          }}
        >
          Executive Intelligence Platform
        </h2>

        <p
          style={{
            marginTop: "10px",
            fontSize: "20px",
            color: "#94A3B8"
          }}
        >
          AI Chief of Staff powered by Microsoft
          Foundry and GPT-4.1 Mini
        </p>
      </div>
    </div>
  );
}

export default Hero;