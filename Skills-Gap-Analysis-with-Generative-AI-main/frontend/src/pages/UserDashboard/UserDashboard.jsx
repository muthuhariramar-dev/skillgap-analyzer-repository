import React, { useState, useEffect, useCallback } from 'react';

import { useAuth } from '../../context/AuthContext';
import { 
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  Cell, PieChart, Pie
} from 'recharts';
import { 
  FaHistory, FaChartLine, FaTrophy, FaLightbulb, 
  FaCalendarAlt, FaCheckCircle, FaExclamationTriangle, FaArrowRight,
  FaSignal, FaChessBoard 
} from 'react-icons/fa';
import { API_ENDPOINTS } from '../../config/api';
import './UserDashboard.css';

const UserDashboard = () => {
  const { user, authFetch } = useAuth();
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchData = useCallback(async () => {
    try {
      setLoading(true);
      const data = await authFetch(`${API_ENDPOINTS.UNIFIED_REPORT}?t=${new Date().getTime()}`, {
        headers: {
          'Cache-Control': 'no-cache',
          'Pragma': 'no-cache'
        }
      });

      if (data.success) {
        setReport(data);
      } else {
        throw new Error(data.message || 'Failed to generate report');
      }
      
      setError(null);
    } catch (err) {
      console.error('Error fetching dashboard data:', err);
      setError('Failed to load your progress report. Please try again later.');
    } finally {
      setLoading(false);
    }
  }, [authFetch]);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  if (loading) {
    return (
      <div className="dashboard-loading">
        <div className="loader"></div>
        <p>Analyzing your performance...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-error glass">
        <FaExclamationTriangle size={48} color="#ff4757" />
        <h2>Connection Error</h2>
        <p>{error}</p>
        <button onClick={fetchData} className="btn-retry">Retry Connection</button>
      </div>
    );
  }

  const moduleData = report ? [
    { name: 'Skill Q&A', value: report.modules.qa.score, color: '#00d2ff' },
    { name: 'Role Analysis', value: report.modules.role.score, color: '#9b59b6' },
    { name: 'Placement Risk', value: report.modules.risk.score, color: '#e67e22' }
  ] : [];

  const levelData = report?.levelStats ? [
    { name: 'Easy', value: report.levelStats.Easy, fill: '#2ecc71' },
    { name: 'Medium', value: report.levelStats.Medium, fill: '#f1c40f' },
    { name: 'Hard', value: report.levelStats.Hard, fill: '#e74c3c' }
  ] : [];

  return (
    <div className="user-dashboard-container animate-fade-in">
      <header className="dashboard-header glass">
        <div className="welcome-section">
          <div className="user-avatar-premium">
            {user?.fullName ? user.fullName.charAt(0).toUpperCase() : 'U'}
          </div>
          <div className="welcome-text">
            <h1 className="gradient-text">Unified Progress Report</h1>
            <p>Welcome back, <strong>{user?.fullName || 'Candidate'}</strong>. Here is your latest placement readiness analysis.</p>
          </div>
        </div>
        <div className="quick-stats">
          <div className="stat-pill">
            <div className="pill-icon"><FaTrophy /></div>
            <div className="pill-content">
              <span className="pill-label">Readiness</span>
              <span className="pill-value">{report?.readiness}</span>
            </div>
          </div>
          <div className="stat-pill highlight">
            <div className="pill-icon"><FaChartLine /></div>
            <div className="pill-content">
              <span className="pill-label">Total Score</span>
              <span className="pill-value">{report?.overallScore || 0}%</span>
            </div>
          </div>
        </div>
      </header>

      <div className="dashboard-grid">
        {/* Performance Trends */}
        <section className="dashboard-item span-two glass">
          <div className="section-header">
            <h3><FaSignal /> Performance Trends</h3>
            <span className="sub-title">Score consistency over time</span>
          </div>
          <div className="chart-container-large">
             {report?.trends?.length > 0 ? (
               <ResponsiveContainer width="100%" height={300}>
                 <LineChart data={report.trends}>
                   <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="rgba(255,255,255,0.1)" />
                   <XAxis dataKey="date" stroke="#94a3b8" />
                   <YAxis domain={[0, 100]} stroke="#94a3b8" />
                   <Tooltip 
                    contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '12px', color: '#fff' }}
                   />
                   <Line type="monotone" dataKey="score" stroke="#00d2ff" strokeWidth={4} dot={{ r: 6, fill: '#00d2ff', strokeWidth: 2, stroke: '#fff' }} activeDot={{ r: 8 }} />
                 </LineChart>
               </ResponsiveContainer>
             ) : (
                <div className="empty-state">
                  <p>Attempt more assessments to view trends.</p>
                </div>
             )}
          </div>
        </section>

        {/* Level Stats */}
        <section className="dashboard-item glass">
          <div className="section-header">
            <h3><FaChessBoard /> Level Distribution</h3>
          </div>
          <div className="chart-wrapper">
            <ResponsiveContainer width="100%" height={220}>
              <PieChart>
                <Pie
                  data={levelData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={80}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {levelData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.fill} />
                  ))}
                </Pie>
                <Tooltip />
                <Legend iconType="circle" />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </section>

        {/* Module Performance */}
        <section className="dashboard-item glass">
          <div className="section-header">
            <h3><FaChartLine /> Module Scores</h3>
          </div>
          <div className="level-grid-vertical">
             {moduleData.map((entry, index) => (
               <div key={index} className="level-row">
                 <div className="level-info">
                   <span className="level-name">{entry.name}</span>
                   <span className="level-percent">{entry.value}%</span>
                 </div>
                 <div className="level-track">
                   <div 
                    className="level-fill" 
                    style={{ 
                      width: `${entry.value}%`,
                      background: `linear-gradient(90deg, ${entry.color}88, ${entry.color})`
                    }}
                   ></div>
                 </div>
               </div>
             ))}
          </div>
        </section>

        {/* Skill Gap Insights */}
        <section className="dashboard-item span-two glass">
          <div className="section-header">
            <h3><FaLightbulb /> Intelligence-Driven Insights</h3>
          </div>
          <div className="insights-grid">
            {report?.recommendations?.length > 0 ? (
              report.recommendations.map((rec, idx) => (
                <div key={idx} className="insight-card">
                  <div className="insight-icon"><FaExclamationTriangle /></div>
                  <div className="insight-main">
                    <h4>{rec.topic || rec}</h4>
                    <p>Potential skill gap detected. Improve proficiency to enhance readiness.</p>
                  </div>
                  <div className="insight-action">
                    <FaArrowRight />
                  </div>
                </div>
              ))
            ) : (
              <div className="empty-state">
                <p>Good job! No critical skill gaps identified so far.</p>
              </div>
            )}
          </div>
        </section>

        {/* Assessment History */}
        <section className="dashboard-item span-three glass table-section">
          <div className="section-header">
            <h3><FaHistory /> Assessment Portfolio</h3>
          </div>
          <div className="premium-table-container">
            <table className="premium-table">
              <thead>
                <tr>
                  <th>DATE</th>
                  <th>MODULE / ROLE</th>
                  <th>PERFORMANCE</th>
                  <th>VERIFICATION</th>
                </tr>
              </thead>
              <tbody>
                {report?.history?.map((item, idx) => (
                  <tr key={idx} className="table-row">
                    <td className="date-cell"><FaCalendarAlt /> {new Date(item.date).toLocaleDateString()}</td>
                    <td className="module-cell"><span className="badge-outline">{item.name}</span></td>
                    <td className="performance-cell">
                      <div className="compact-score">
                        <span className="score-num">{item.score}%</span>
                        <div className="progress-mini">
                           <div className="fill" style={{ width: `${item.score}%`, backgroundColor: item.score >= 75 ? '#2ecc71' : item.score >= 40 ? '#f1c40f' : '#e74c3c' }}></div>
                        </div>
                      </div>
                    </td>
                    <td className="status-cell"><span className="status-pill verified"><FaCheckCircle /> ANALYZED</span></td>
                  </tr>
                ))}
                {(!report?.history || report.history.length === 0) && (
                  <tr>
                    <td colSpan="4" className="empty-row text-center">No assessment data found. Start your first test to see results here!</td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </div>
  );
};

export default UserDashboard;
