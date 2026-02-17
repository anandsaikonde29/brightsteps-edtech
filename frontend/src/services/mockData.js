// Mock data for demo mode - works without backend

export const DEMO_USERS = {
  teacher1: { id: 1, username: 'teacher1', email: 'teacher@demo.com', role: 'teacher', password: 'password123' },
  student1: { id: 2, username: 'student1', email: 'student@demo.com', role: 'student', grade_level: 5, password: 'password123' },
  parent1: { id: 3, username: 'parent1', email: 'parent@demo.com', role: 'parent', password: 'password123' }
}

export const DEMO_QUIZZES = [
  { id: 1, title: 'Math Basics - Addition', description: 'Test your addition skills', subject: 'Math', grade_level: 5, question_count: 3, questions: [
    { id: 1, order: 0, question_text: 'What is 15 + 27?', options: [
      { id: 1, order: 0, option_text: '40', is_correct: false },
      { id: 2, order: 1, option_text: '42', is_correct: true },
      { id: 3, order: 2, option_text: '41', is_correct: false }
    ]},
    { id: 2, order: 1, question_text: 'What is 50 - 23?', options: [
      { id: 4, order: 0, option_text: '27', is_correct: true },
      { id: 5, order: 1, option_text: '26', is_correct: false }
    ]}
  ]},
  { id: 2, title: 'Science - Plants', description: 'Learn about plants', subject: 'Science', grade_level: 5, question_count: 2, questions: [
    { id: 3, order: 0, question_text: 'What do plants need to grow?', options: [
      { id: 6, order: 0, option_text: 'Water only', is_correct: false },
      { id: 7, order: 1, option_text: 'Water, sunlight, and soil', is_correct: true }
    ]}
  ]}
]

export const DEMO_STUDENT_DASHBOARD = {
  statistics: { total_attempts: 5, average_score: 78, completed_attempts: 5, recent_activity_count: 3 },
  subject_performance: [
    { subject: 'Math', average_score: 85, attempt_count: 3 },
    { subject: 'Science', average_score: 70, attempt_count: 2 }
  ],
  recent_attempts: [
    { id: 1, percentage: 90, completed_at: new Date().toISOString() },
    { id: 2, percentage: 75, completed_at: new Date(Date.now() - 86400000).toISOString() }
  ],
  learning_paths: [
    { id: 1, title: 'Personalized Path', description: 'Based on your performance', items: [
      { id: 1, order: 1, title: 'Math Practice', status: 'completed' },
      { id: 2, order: 2, title: 'Science Quiz', status: 'pending' }
    ]}
  ]
}

export const DEMO_TEACHER_DASHBOARD = {
  statistics: { total_quizzes: 2, total_students: 5, total_attempts: 12, average_performance: 82 },
  quizzes: DEMO_QUIZZES,
  quiz_performance: [
    { quiz_id: 1, quiz_title: 'Math Basics - Addition', average_score: 88, attempt_count: 8 },
    { quiz_id: 2, quiz_title: 'Science - Plants', average_score: 75, attempt_count: 4 }
  ],
  student_clusters: [
    { cluster_id: 0, name: 'High Performers', student_count: 2, students: [{ id: 1, username: 'student1' }], stats: { avg_score: 0.9, avg_attempts: 5 } },
    { cluster_id: 1, name: 'Average Performers', student_count: 2, students: [{ id: 2, username: 'student2' }], stats: { avg_score: 0.75, avg_attempts: 3 } }
  ]
}
