import { useEffect, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { getPopulationByRegion } from "./api";

const formatNumber = (n) => n.toLocaleString("fr-FR");

export default function App() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    getPopulationByRegion()
      .then((points) =>
        setData(
          points
            .map((p) => ({ name: p.region_name, population: p.value }))
            .sort((a, b) => b.population - a.population)
        )
      )
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="mx-auto max-w-4xl p-6">
      <h1 className="text-2xl font-bold">Open Data Maroc</h1>
      <p className="mb-6 text-gray-600">
        Population légale par région, RGPH 2024 (source : HCP)
      </p>

      {loading && <p>Chargement…</p>}
      {error && <p className="text-red-600">{error}</p>}

      {!loading && !error && (
        <div className="h-[520px]">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data} layout="vertical" margin={{ left: 40 }}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis type="number" tickFormatter={formatNumber} />
              <YAxis type="category" dataKey="name" width={170} />
              <Tooltip formatter={(v) => formatNumber(v)} />
              <Bar dataKey="population" fill="#0f766e" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </main>
  );
}