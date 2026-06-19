import { useState } from "react";
import api from "../services/api";

function UploadResume() {
  const [file, setFile] = useState(null);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a resume");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      const response = await api.post(
        "/upload-resume",
        formData
      );

      setData(response.data);
    } catch (error) {
      console.log(error);
      alert("Upload failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>

      <div
        style={{
          background: "white",
          padding: "25px",
          borderRadius: "15px",
          boxShadow: "0 5px 15px rgba(0,0,0,0.1)",
          marginBottom: "30px",
        }}
      >
        <input
          type="file"
          accept=".pdf,.docx"
          onChange={(e) =>
            setFile(e.target.files[0])
          }
        />

        <button
          onClick={handleUpload}
          style={{
            marginLeft: "20px",
            padding: "10px 20px",
            background: "#2563eb",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
          }}
        >
          Upload Resume
        </button>
      </div>

      {loading && (
        <h2 style={{ color: "#2563eb" }}>
          Parsing Resume...
        </h2>
      )}

      {data && (
        <div
          style={{
            background: "white",
            padding: "25px",
            borderRadius: "15px",
            boxShadow: "0 5px 15px rgba(0,0,0,0.1)",
          }}
        >
          <h2>{data.name}</h2>

          <p>
            <b>Email:</b> {data.email}
          </p>

          <p>
            <b>Phone:</b> {data.phone}
          </p>

          <h3>Skills</h3>

          <div
            style={{
              display: "flex",
              flexWrap: "wrap",
              gap: "10px",
            }}
          >
            {data.skills.map((skill, index) => (
              <span
                key={index}
                style={{
                  background: "#dbeafe",
                  color: "#1e40af",
                  padding: "8px 12px",
                  borderRadius: "20px",
                }}
              >
                {skill}
              </span>
            ))}
          </div>

          <h3 style={{ marginTop: "25px" }}>
            Education
          </h3>

          <ul>
            {data.education.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>

          <h3>Experience</h3>

          <ul>
            {data.experience.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>

          <h3>Projects</h3>

          <ul>
            {data.projects.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>

          <h3>LinkedIn</h3>
          <p>{data.linkedin || "Not Found"}</p>

          <h3>GitHub</h3>
          <p>{data.github || "Not Found"}</p>
        </div>
      )}
    </div>
  );
}

export default UploadResume;