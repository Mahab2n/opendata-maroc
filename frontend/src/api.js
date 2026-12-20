const BASE = "/api";

export async function getPopulationByRegion() {
  const res = await fetch(
    `${BASE}/datapoints/?indicator=population_legale&level=region`
  );
  if (!res.ok) throw new Error(`Erreur API (${res.status})`);
  const data = await res.json();
  return data.results;
}