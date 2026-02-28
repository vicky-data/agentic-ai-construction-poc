import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip,
    Legend,
    ResponsiveContainer,
    CartesianGrid,
    Area,
    AreaChart,
} from "recharts";

export default function ProgressChart({ data }) {
    return (
        <ResponsiveContainer width="100%" height={260}>
            <AreaChart data={data}>
                <defs>
                    <linearGradient id="gradPlanned" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#4f8cff" stopOpacity={0.3} />
                        <stop offset="100%" stopColor="#4f8cff" stopOpacity={0} />
                    </linearGradient>
                    <linearGradient id="gradActual" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#fb923c" stopOpacity={0.3} />
                        <stop offset="100%" stopColor="#fb923c" stopOpacity={0} />
                    </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" tick={{ fontSize: 11 }} />
                <YAxis tick={{ fontSize: 11 }} />
                <Tooltip />
                <Legend />
                <Area
                    type="monotone"
                    dataKey="planned_progress"
                    stroke="#4f8cff"
                    strokeWidth={2.5}
                    fill="url(#gradPlanned)"
                    name="Planned"
                    dot={false}
                    activeDot={{ r: 5, strokeWidth: 0 }}
                />
                <Area
                    type="monotone"
                    dataKey="actual_progress"
                    stroke="#fb923c"
                    strokeWidth={2.5}
                    fill="url(#gradActual)"
                    name="Actual"
                    dot={false}
                    activeDot={{ r: 5, strokeWidth: 0 }}
                />
            </AreaChart>
        </ResponsiveContainer>
    );
}