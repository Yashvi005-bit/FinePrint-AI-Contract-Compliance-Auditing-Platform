import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a PDF first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/documents/upload",
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Upload failed.");
      }

      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>Fineprint</h1>
      <h2>Contract & Compliance Auditor</h2>

      <p>Upload your vendor contract in PDF format.</p>

      <input
        type="file"
        accept=".pdf,application/pdf"
        onChange={(e) => {
          setFile(e.target.files[0]);
          setResult(null);
          setError("");
        }}
      />

      <br /><br />

      <button onClick={handleUpload} disabled={loading}>
        {loading ? "Uploading..." : "Upload Contract"}
      </button>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {result && (
        <div>
          <h3>{result.message}</h3>
          <p>Filename: {result.filename}</p>
          <p>Total Pages: {result.total_pages}</p>

          <h3>Extracted Content</h3>

          {result.pages.map((page) => (
            <div key={page.page_number}>
              <h4>Page {page.page_number}</h4>
              <pre style={{ whiteSpace: "pre-wrap" }}>
                {page.text}
              </pre>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;