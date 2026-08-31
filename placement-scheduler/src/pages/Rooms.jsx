import { useEffect, useState } from "react";
import { Search } from "lucide-react";
import { getRooms } from "../services/api";

export default function Rooms() {
  const [rooms, setRooms] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadRooms = async () => {
    try {
      setLoading(true);
      setError("");

      const data = await getRooms();
      setRooms(data.rooms || []);
    } catch (err) {
      console.error(err);
      setError("Unable to load rooms");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    // Initial data load is intentionally triggered once on mount.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    loadRooms();
  }, []);

  const filteredRooms = rooms.filter((item) => {
    const text = `
      ${item.id || ""}
      ${item.name || ""}
      ${item.floor || ""}
    `.toLowerCase();

    return text.includes(search.toLowerCase());
  });

  return (
    <div className="schedule-page">
      <div className="page-header">
        <div>
          <p className="eyebrow">PLACEMENT MANAGEMENT</p>

          <h1>Rooms</h1>

          <p className="subtitle">
            View all interview rooms available for placements.
          </p>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>Room List</h2>

            <p>{filteredRooms.length} rooms</p>
          </div>

          <div className="search-box">
            <Search size={17} />

            <input
              type="text"
              placeholder="Search room ID, name, floor..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
        </div>

        {loading && <div className="loading">Loading rooms...</div>}

        {error && <div className="error">{error}</div>}

        {!loading && !error && (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>NAME</th>
                  <th>FLOOR</th>
                  <th>CAPACITY</th>
                </tr>
              </thead>

              <tbody>
                {filteredRooms.map((item) => (
                  <tr key={item.id}>
                    <td>
                      <strong>{item.id}</strong>
                    </td>

                    <td>{item.name}</td>

                    <td>Floor {item.floor}</td>

                    <td>{item.capacity} people</td>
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
