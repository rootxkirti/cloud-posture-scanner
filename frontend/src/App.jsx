import { useEffect, useState } from "react";
import axios from "axios";

function App() {

  const [instances, setInstances] = useState([]);
  const [buckets, setBuckets] = useState([]);
  const [cisResults, setCisResults] = useState([]);
  const [loading, setLoading] = useState(false);


const runScan = () => {
  setLoading(true);

  axios
    .post("http://127.0.0.1:8000/scan")
    .then(() => {
      loadData();
      alert("Scan completed!");
    })
    .catch((error) => {
      console.log(error);
    })
    .finally(() => {
      setLoading(false);
    });
};
useEffect(() => {
    loadData();
}, []);
    const loadData = () => {
    axios
      .get("http://127.0.0.1:8000/instances")
      .then((response) => {

        setInstances(response.data);

      })
      .catch((error) => {

        console.log(error);

      });
    axios
      .get("http://127.0.0.1:8000/buckets")
      .then((response) => {
         setBuckets(response.data);
      })
     .catch((error) => {
        console.log(error);
        
      });
      axios
  .get("http://127.0.0.1:8000/cis-results")
  .then((response) => {
    setCisResults(response.data);
  })
  .catch((error) => {
    console.log(error);
  });

  };

return (
  <div className="min-h-screen bg-gradient-to-br from-slate-100 via-white to-blue-100">

    {/* Navbar */}
    <nav className="bg-white/80 backdrop-blur-lg shadow-lg sticky top-0 z-50">
  <div className="max-w-screen-xl mx-auto px-8 pt-8 flex justify-between items-center">

  <div>
    <h2 className="text-3xl font-bold text-gray-800">
      Cloud Posture Scanner
    </h2>

    <p className="text-gray-500">
      Monitor your AWS security posture in real time.
    </p>
  </div>

  <button
  onClick={runScan}
  disabled={loading}
  className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white px-6 py-3 rounded-xl shadow-lg transition-all duration-300"
>
  {loading ? "Scanning..." : "🔄 Run Scan"}
</button>

</div>

    </nav>

    <div className="max-w-7xl mx-auto p-8">

      {/* Summary Cards */}

      <div className="grid grid-cols-4 gap-6 mb-10">

        {/* EC2 */}

        <div className="bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl hover:-translate-y-1 transition-all duration-300">

          <h3 className="text-blue-600 text-lg">
           EC2 Instances
          </h3>

          <p className="text-5xl font-bold mt-3">
            {instances.length}
          </p>

        </div>

        {/* Buckets */}

        <div className="bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl hover:-translate-y-1 transition-all duration-300">

          <h3 className="text-purple-600 text-lg">
            S3 Buckets
          </h3>

          <p className="text-5xl font-bold mt-3">
            {buckets.length}
          </p>

        </div>

        {/* PASS */}

        <div className="bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl hover:-translate-y-1 transition-all duration-300">

          <h3 className="text-green-600 text-lg">
            PASS
          </h3>

          <p className="text-5xl font-bold mt-3 text-green-600">
            {
              cisResults.filter(
                r => r.status === "PASS"
              ).length
            }
          </p>

        </div>

        {/* FAIL */}

        <div className="bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl hover:-translate-y-1 transition-all duration-300">

          <h3 className="text-red-600 text-lg">
            FAIL
          </h3>

          <p className="text-5xl font-bold mt-3 text-red-600">
            {
              cisResults.filter(
                r => r.status === "FAIL"
              ).length
            }
          </p>

        </div>

      </div>

      <h2 className="text-3xl font-semibold mb-4 text-gray-700">
   💻 EC2 Instances
</h2>

<div className="bg-white rounded-2xl shadow-lg overflow-hidden mb-10">

  <table className="min-w-full divide-y divide-gray-200">

    <thead className="bg-blue-50">

      <tr>

        <th className="text-left px-6 py-4">Instance ID</th>

        <th className="text-left px-6 py-4">Type</th>

        <th className="text-left px-6 py-4">Region</th>

        <th className="text-left px-6 py-4">Public IP</th>

      </tr>

    </thead>

    <tbody>

      {instances.map((instance) => (

        <tr
          key={instance.instance_id}
          className="border-t hover:bg-gray-50 transition"
        >

          <td className="px-6 py-4 font-mono text-sm">
            {instance.instance_id}
          </td>

          <td className="px-6 py-4">
            {instance.instance_type}
          </td>

          <td className="px-6 py-4">
            {instance.region}
          </td>

          <td className="px-6 py-4">
            {instance.public_ip || "N/A"}
          </td>

        </tr>

      ))}

    </tbody>

  </table>

</div>

<h2 className="text-3xl font-semibold mb-4 text-gray-700">
  🪣 S3 Buckets
</h2>

<div className="bg-white rounded-2xl shadow-lg overflow-hidden mb-10">

<table className="min-w-full divide-y divide-gray-200">

<thead className="bg-blue-50">

<tr>

<th className="text-left px-6 py-4">Bucket</th>

<th className="text-left px-6 py-4">Region</th>

<th className="text-left px-6 py-4">Encryption</th>

<th className="text-left px-6 py-4">Public</th>

</tr>

</thead>

<tbody>

{buckets.map((bucket)=>(

<tr
key={bucket.bucket_name}
className="border-t hover:bg-gray-50 transition"
>

<td className="px-6 py-4 font-medium">

{bucket.bucket_name}

</td>

<td className="px-6 py-4">

{bucket.region}

</td>

<td className="px-6 py-4">

{bucket.encrypted ? "✅ Enabled" : "❌ Disabled"}

</td>

<td className="px-6 py-4">

{bucket.public ? "🌍 Public" : "🔒 Private"}

</td>

</tr>

))}

</tbody>

</table>

</div>

<h2 className="text-3xl font-semibold mb-4 text-gray-700">
🛡️ Security Checks
</h2>

<div className="space-y-4">

{cisResults.map((result,index)=>(

<div
key={index}
className="bg-white rounded-2xl shadow-lg p-5 flex justify-between items-center hover:shadow-xl transition"
>

<div>

<h3 className="font-semibold text-lg">

{result.check}

</h3>

<p className="text-gray-500 text-sm">

{result.evidence}

</p>

</div>

<span
className={`px-5 py-2 rounded-full font-semibold ${
result.status==="PASS"
? "bg-green-100 text-green-700"
: "bg-red-100 text-red-700"
}`}
>

{result.status}

</span>

</div>

))}

</div>

    </div>

  </div>
);
}

export default App;