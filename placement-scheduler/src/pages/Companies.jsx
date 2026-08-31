import { useEffect, useState } from "react";
import { Search } from "lucide-react";
import { getCompanies } from "../services/api";

export default function Companies() {
  const [companies, setCompanies] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadCompanies = async () => {
    try {
      setLoading(true);
      setError("");

      const data = await getCompanies();
      setCompanies(data.companies || []);
    } catch (err) {
      console.error(err);
      setError("Unable to load companies");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    // Initial data load is intentionally triggered once on mount.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    loadCompanies();
  }, []);

  const filteredCompanies = companies.filter((item) => {
    const text = `
      ${item.id || ""}
      ${item.name || ""}
      ${item.priority || ""}
    `.toLowerCase();

    return text.includes(search.toLowerCase());
  });

  return (
    <div className="schedule-page">
      <div className="page-header">
        <div>
          <p className="eyebrow">PLACEMENT MANAGEMENT</p>

          <h1>Companies</h1>

          <p className="subtitle">
            View all companies participating in placements.
          </p>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>Company List</h2>

            <p>{filteredCompanies.length} companies</p>
          </div>

          <div className="search-box">
            <Search size={17} />

            <input
              type="text"
              placeholder="Search company name, ID, priority..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
        </div>

        {loading && <div className="loading">Loading companies...</div>}

        {error && <div className="error">{error}</div>}

        {!loading && !error && (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>NAME</th>
                  <th>CGPA CUTOFF</th>
                  <th>PANELS</th>
                  <th>DURATION (MIN)</th>
                  <th>PRIORITY</th>
                </tr>
              </thead>

              <tbody>
                {filteredCompanies.map((item) => (
                  <tr key={item.id}>
                    <td>
                      <strong>{item.id}</strong>
                    </td>

                    <td>{item.name}</td>

                    <td>{item.cgpa_cutoff}</td>

                    <td>{item.panel_count}</td>

                    <td>{item.interview_duration}</td>

                    <td>
                      <span
                        className={`priority ${item.priority.toLowerCase()}`}
                      >
                        {item.priority}
                      </span>
                    </td>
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
