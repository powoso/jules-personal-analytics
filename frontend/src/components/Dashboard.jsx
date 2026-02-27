import React, { useEffect, useState } from 'react';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Activity, Moon, Clock, Brain, Smartphone } from 'lucide-react';
import { fetchDashboardData } from '../api';

const Dashboard = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const getData = async () => {
      try {
        const result = await fetchDashboardData();
        setData(result);
      } catch (err) {
        setError('Failed to fetch data. Ensure backend is running.');
      } finally {
        setLoading(false);
      }
    };
    getData();
  }, []);

  if (loading) return <div className="loading">Loading Dashboard...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <h1>Personal Analytics Dashboard</h1>
        <p>Optimize your routine with data-driven insights.</p>
      </header>

      {/* KPI Cards */}
      <div className="kpi-grid">
        <div className="kpi-card">
            <div className="kpi-header"><Moon size={20} /> Avg Sleep</div>
            <div className="kpi-value">
                {(data.data.reduce((acc, curr) => acc + curr.sleep_hours, 0) / data.data.length).toFixed(1)} hrs
            </div>
        </div>
        <div className="kpi-card">
            <div className="kpi-header"><Activity size={20} /> Avg Exercise</div>
            <div className="kpi-value">
                {(data.data.reduce((acc, curr) => acc + curr.exercise_minutes, 0) / data.data.length).toFixed(0)} mins
            </div>
        </div>
        <div className="kpi-card">
            <div className="kpi-header"><Brain size={20} /> Avg Deep Work</div>
            <div className="kpi-value">
                {(data.data.reduce((acc, curr) => acc + curr.deep_work_hours, 0) / data.data.length).toFixed(1)} hrs
            </div>
        </div>
        <div className="kpi-card">
            <div className="kpi-header"><Smartphone size={20} /> Avg Screen Time</div>
            <div className="kpi-value">
                {(data.data.reduce((acc, curr) => acc + curr.total_screen_time_hours, 0) / data.data.length).toFixed(1)} hrs
            </div>
        </div>
      </div>

      {/* Main Charts */}
      <div className="charts-grid">
        <div className="chart-card">
          <h3>Sleep vs Productivity</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={data.data}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" tickFormatter={(str) => str.slice(5)} />
              <YAxis yAxisId="left" label={{ value: 'Sleep (hrs)', angle: -90, position: 'insideLeft' }} />
              <YAxis yAxisId="right" orientation="right" label={{ value: 'Deep Work (hrs)', angle: 90, position: 'insideRight' }} />
              <Tooltip />
              <Legend />
              <Line yAxisId="left" type="monotone" dataKey="sleep_hours" stroke="#8884d8" name="Sleep" />
              <Line yAxisId="right" type="monotone" dataKey="deep_work_hours" stroke="#82ca9d" name="Deep Work" />
            </LineChart>
          </ResponsiveContainer>
          <div className="correlation-tag">
            Correlation: {data.correlations.sleep_productivity}
          </div>
        </div>

        <div className="chart-card">
          <h3>Screen Time Breakdown</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={data.data}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" tickFormatter={(str) => str.slice(5)} />
              <YAxis label={{ value: 'Hours', angle: -90, position: 'insideLeft' }} />
              <Tooltip />
              <Legend />
              <Bar dataKey="social_screen_time_hours" stackId="a" fill="#ff8042" name="Social" />
              <Bar dataKey="productivity_screen_time_hours" stackId="a" fill="#0088fe" name="Productivity" />
            </BarChart>
          </ResponsiveContainer>
           <div className="correlation-tag">
            Social vs Work Correlation: {data.correlations.social_productivity}
          </div>
        </div>
      </div>

      {/* AI Insights */}
      <div className="insights-section">
        <h3><Brain size={24} style={{marginBottom: -5, marginRight: 8}}/> AI Generated Insights</h3>
        <ul className="insights-list">
            {data.insights.map((insight, index) => (
                <li key={index}>{insight}</li>
            ))}
        </ul>
      </div>
    </div>
  );
};

export default Dashboard;
