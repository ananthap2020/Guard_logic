import { useEffect, useState } from "react";
import {
  CalendarDays,
  Search,
  RefreshCw,
} from "lucide-react";

export default function Schedule() {
  const [schedule, setSchedule] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadSchedule = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(
        "http://localhost:8000/api/schedule"
      );

      if (!response.ok) {
        throw new Error("Failed to load schedule");
      }

      const data = await response.json();

      setSchedule(data.schedule || []);

    } catch (err) {
      console.error(err);
      setError("Unable to load schedule");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadSchedule();
  }, []);

  const filteredSchedule = schedule.filter((item) => {
    const text = `
      ${item.company_name || ""}
      ${item.student_name || ""}
      ${item.room_name || ""}
      ${item.panel_id || ""}
    `.toLowerCase();

    return text.includes(search.toLowerCase());
  });

  return (
    <div className="schedule-page">

      <div className="page-header">

        <div>
          <p className="eyebrow">
            PLACEMENT MANAGEMENT
          </p>

          <h1>
            Schedule
          </h1>

          <p className="subtitle">
            View and manage scheduled interviews.
          </p>
        </div>

        <button
          className="refresh-button"
          onClick={loadSchedule}
        >
          <RefreshCw size={17} />
          Refresh
        </button>

      </div>

      <div className="panel">

        <div className="panel-header">

          <div>
            <h2>
              Interview Schedule
            </h2>

            <p>
              {filteredSchedule.length} interviews
            </p>
          </div>

          <div className="search-box">

            <Search size={17} />

            <input
              type="text"
              placeholder="Search company, student, room..."
              value={search}
              onChange={(e) =>
                setSearch(e.target.value)
              }
            />

          </div>

        </div>

        {loading && (
          <div className="loading">
            Loading schedule...
          </div>
        )}

        {error && (
          <div className="error">
            {error}
          </div>
        )}

        {!loading && !error && (
          <div className="table-wrapper">

            <table>

              <thead>
                <tr>
                  <th>TIME</th>
                  <th>COMPANY</th>
                  <th>STUDENT</th>
                  <th>ROOM</th>
                  <th>PANEL</th>
                  <th>STATUS</th>
                </tr>
              </thead>

              <tbody>

                {filteredSchedule
                  .slice(0, 100)
                  .map((item, index) => (

                    <tr
                      key={
                        item.id ||
                        `${item.student_name}-${index}`
                      }
                    >

                      <td className="time">
                        {item.start}
                      </td>

                      <td>
                        <strong>
                          {item.company_name}
                        </strong>
                      </td>

                      <td>
                        {item.student_name}
                      </td>

                      <td>
                        {item.room_name}
                      </td>

                      <td>
                        {item.panel_id}
                      </td>

                      <td>
                        <span className="status confirmed">
                          Scheduled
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