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

export default function CostChart({ data }) {
    return (
        <ResponsiveContainer width="100%" height={260}>
            <AreaChart data={data}>
                <defs>
                    <linearGradient id="gradPCost" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#34d399" stopOpacity={0.3} />
                        <stop offset="100%" stopColor="#34d399" stopOpacity={0} />
                    </linearGradient>
                    <linearGradient id="gradACost" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#f87171" stopOpacity={0.3} />
                        <stop offset="100%" stopColor="#f87171" stopOpacity={0} />
                    </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" tick={{ fontSize: 11 }} />
                <YAxis tick={{ fontSize: 11 }} />
                <Tooltip />
                <Legend />
                <Area
                    type="monotone"
                    dataKey="planned_cost"
                    stroke="#34d399"
                    strokeWidth={2.5}
                    fill="url(#gradPCost)"
                    name="Planned Cost"
                    dot={false}
                    activeDot={{ r: 5, strokeWidth: 0 }}
                />
                <Area
                    type="monotone"
                    dataKey="actual_cost"
                    stroke="#f87171"
                    strokeWidth={2.5}
                    fill="url(#gradACost)"
                    name="Actual Cost"
                    dot={false}
                    activeDot={{ r: 5, strokeWidth: 0 }}
                />
            </AreaChart>
        </ResponsiveContainer>
    );
}