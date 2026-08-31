import { useEffect, useState } from "react";
import { Search } from "lucide-react";
import { getStudents } from "../services/api";

export default function Students() {
  const [students, setStudents] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadStudents = async () => {
    try {
      setLoading(true);
      setError("");

      const data = await getStudents();
      setStudents(data.students || []);
    } catch (err) {
      console.error(err);
      setError("Unable to load students");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    // Initial data load is intentionally triggered once on mount.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    loadStudents();
  }, []);

  const filteredStudents = students.filter((item) => {
    const text = `
      ${item.id || ""}
      ${item.name || ""}
      ${item.branch || ""}
    `.toLowerCase();

    return text.includes(search.toLowerCase());
  });

  return (
    <div className="schedule-page">
      <div className="page-header">
        <div>
          <p className="eyebrow">PLACEMENT MANAGEMENT</p>

          <h1>Students</h1>

          <p className="subtitle">
            View all students participating in placements.
          </p>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>Student List</h2>

            <p>{filteredStudents.length} students</p>
          </div>

          <div className="search-box">
            <Search size={17} />

            <input
              type="text"
              placeholder="Search student name, ID, branch..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
        </div>

        {loading && <div className="loading">Loading students...</div>}

        {error && <div className="error">{error}</div>}

        {!loading && !error && (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>NAME</th>
                  <th>CGPA</th>
                  <th>BRANCH</th>
                  <th>SHORTLISTED</th>
                </tr>
              </thead>

              <tbody>
                {filteredStudents.map((item) => (
                  <tr key={item.id}>
                    <td>
                      <strong>{item.id}</strong>
                    </td>

                    <td>{item.name}</td>

                    <td>{item.cgpa}</td>

                    <td>{item.branch}</td>

                    <td>{item.shortlisted_companies.length}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
