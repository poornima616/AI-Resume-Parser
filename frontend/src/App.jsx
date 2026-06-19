import UploadResume from "./components/UploadResume";

function App() {
  return (
    <div
      style={{
        minHeight: "100vh",
        background: "#f4f7fc",
        padding: "40px",
      }}
    >
      <h1
        style={{
          textAlign: "center",
          color: "#1e3a8a",
          marginBottom: "30px",
        }}
      >
        AI Resume Parser Dashboard
      </h1>

      <UploadResume />
    </div>
  );
}

export default App;