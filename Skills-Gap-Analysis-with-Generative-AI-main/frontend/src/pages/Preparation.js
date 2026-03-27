// src/pages/Preparation.js
import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { FaArrowLeft, FaBook, FaBrain, FaChartLine, FaRocket, FaShieldAlt } from 'react-icons/fa';
import AssessmentEngine from '../components/SkillEvaluation/AssessmentEngine';
import '../styles/PlacementsPage.css';

const Preparation = () => {
  const [activeTab, setActiveTab] = useState('technical');
  const [loading, setLoading] = useState(false);
  const [selectedTopic, setSelectedTopic] = useState('');
  const [showAssessment, setShowAssessment] = useState(false);
  const [selectedQuestions, setSelectedQuestions] = useState(null);
  const [errorStatus, setErrorStatus] = useState('');

  const categories = {
    technical: {
      name: 'Technical Interview',
      path: 'technical-interview',
      icon: <FaBook />,
      topics: [
        'Data Structures & Algorithms', 'Web Development', 'Machine Learning',
        'Database Management', 'Cloud Computing', 'Cybersecurity',
        'Mobile Development', 'DevOps'
      ]
    },
    aptitude: {
      name: 'Aptitude Test',
      path: 'aptitude-test',
      icon: <FaChartLine />,
      topics: [
        'Quantitative Aptitude', 'Logical Reasoning', 'Verbal Ability',
        'Data Interpretation', 'Problem Solving', 'Critical Thinking',
        'Pattern Recognition', 'Mathematical Skills'
      ]
    },
    mock: {
      name: 'Mock Interview',
      path: 'mock-interview',
      icon: <FaBrain />,
      topics: [
        'HR Interview', 'Behavioural Questions', 'System Design',
        'Culture Fit', 'Problem Solving', 'Salary Negotiation'
      ]
    },
    communication: {
      name: 'Communication Skills',
      path: 'communication-skills',
      icon: <FaRocket />,
      topics: [
        'Public Speaking', 'Verbal Communication', 'Written Communication',
        'Body Language', 'Active Listening', 'Presentation Skills',
        'Interpersonal Skills'
      ]
    },
    company: {
      name: 'Company Test Practice',
      path: 'company-test-practice',
      icon: <FaShieldAlt />,
      topics: ['TCS', 'Wipro', 'CTS']
    }
  };

  const slugify = (text) => {
    return text.toLowerCase()
      .replace(/ & /g, '-')
      .replace(/ \/ /g, '-')
      .replace(/ /g, '-');
  };

  const shuffle = (array) => {
    let currentIndex = array.length, randomIndex;
    while (currentIndex !== 0) {
      randomIndex = Math.floor(Math.random() * currentIndex);
      currentIndex--;
      [array[currentIndex], array[randomIndex]] = [array[randomIndex], array[currentIndex]];
    }
    return array;
  };

  const loadAndStartAssessment = async (topic) => {
    setLoading(true);
    setSelectedTopic(topic);
    setErrorStatus('');

    try {
      const categoryPath = categories[activeTab].path;
      const subtopicSlug = slugify(topic);
      const url = `${process.env.PUBLIC_URL}/datasets/${categoryPath}/${subtopicSlug}.json`;

      const response = await fetch(url);
      if (!response.ok) throw new Error('Dataset not found');

      const dataset = await response.json();

      if (!dataset || dataset.length === 0) {
        throw new Error('Dataset empty');
      }

      // Select 13 random questions and shuffle
      const shuffled = shuffle([...dataset]);
      const picked = shuffled.slice(0, 13);

      setSelectedQuestions(picked);
      setShowAssessment(true);
    } catch (err) {
      console.error('Error loading dataset:', err);
      setErrorStatus("Questions are being prepared. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const renderContent = () => {
    if (loading) {
      return (
        <div className="ai-loading">
          <div className="loading-spinner"></div>
          <h3>Loading Dataset...</h3>
          <p>Preparing questions for {selectedTopic}</p>
        </div>
      );
    }

    if (errorStatus) {
      return (
        <div className="welcome-section" style={{ border: '2px dashed #f87171' }}>
          <div className="welcome-icon" style={{ color: '#f87171' }}>
            <FaShieldAlt />
          </div>
          <h3>Availability Issue</h3>
          <p style={{ color: '#ef4444', fontWeight: 'bold' }}>{errorStatus}</p>
          <button className="primary-button" style={{ marginTop: '20px' }} onClick={() => setErrorStatus('')}>
            Back to Topics
          </button>
        </div>
      );
    }

    return (
      <div className="welcome-section">
        <div className="welcome-icon">
          <FaBrain />
        </div>
        <h3>Welcome to Preparation Center</h3>
        <div className="welcome-info">
          <div className="info-item">
            <h4>Ready to Practice?</h4>
            <p>Select a category from the left and choose a topic to start your practice MCQ assessment.</p>
          </div>
          <div className="info-item">
            <h4>Assessment Structure</h4>
            <p>Each session contains 13 randomly selected questions to ensure variety every time you test.</p>
          </div>
          <div className="info-item">
            <h4>Proctored Environment</h4>
            <p>Assessments include AI proctoring features. Maintain focus and stay in your browser tab.</p>
          </div>
        </div>
        <div className="quick-stats">
          <div className="stat">
            <span className="stat-number">32</span>
            <span className="stat-label">Subtopics</span>
          </div>
          <div className="stat">
            <span className="stat-number">1600+</span>
            <span className="stat-label">Total Questions</span>
          </div>
        </div>
      </div>
    );
  };

  const renderTopicList = () => {
    const currentCategory = categories[activeTab];
    return (
      <div className="topics-grid">
        {currentCategory.topics.map((topic, index) => (
          <div key={index} className="topic-card-wrapper">
            <button
              className={`topic-card ${selectedTopic === topic ? 'active' : ''}`}
              onClick={() => loadAndStartAssessment(topic)}
            >
              <h4>{topic}</h4>
              <p>Practice MCQ Assessment</p>
              <FaArrowLeft className="card-arrow" />
            </button>
            <button
              className="quick-assess-btn"
              onClick={() => loadAndStartAssessment(topic)}
            >
              <FaChartLine /> Take Assessment
            </button>
          </div>
        ))}
      </div>
    );
  };

  if (showAssessment) {
    return (
      <AssessmentEngine
        role={selectedTopic}
        mcqCount={13}
        codingCount={0}
        preloadedQuestions={selectedQuestions}
        onExit={() => setShowAssessment(false)}
        module="placement-risk"
      />
    );
  }

  return (
    <div className="preparation-layout">
      {/* LEFT SIDE — VERTICAL MENU (PRIMARY NAVIGATION) */}
      <aside className="sidebar-nav">
        <div className="sidebar-header">
          <Link to="/placements" className="back-button">
            <FaArrowLeft />
          </Link>
          <h1 className="sidebar-title">Preparation Center</h1>
        </div>
        <div className="sidebar-menu">
          {Object.entries(categories).map(([id, cat]) => (
            <button
              key={id}
              className={`menu-item ${activeTab === id ? 'active' : ''}`}
              onClick={() => setActiveTab(id)}
            >
              {cat.icon} <span>{cat.name}</span>
            </button>
          ))}
        </div>
      </aside>

      {/* CENTER AREA — CONTENT DISPLAY */}
      <main className="content-display">
        <div className="topics-scroll-area">
          {renderTopicList()}
        </div>
      </main>

      {/* RIGHT SIDE — PREPARATION PANEL */}
      <section className="preparation-panel">
        <div className="panel-inner">
          {renderContent()}
        </div>
      </section>
    </div>
  );
};

export default Preparation;
