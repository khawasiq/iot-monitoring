import { useParams, Link } from "react-router";
export default function HomeDetail() {
  const { homeId } = useParams();
  return (
    <div className="space-y-4 rounded-xl bg-slate-800 p-8 shadow-lg">
      <Link to="/home" className="text-sm text-slate-400 hover:text-white">
        ← Back to locations
      </Link>
      <h2 className="text-xl font-bold text-white">Home #{homeId}</h2>
      <p className="text-slate-300">Devices will be listed here.</p>
    </div>
  );
}
