<template>
  <div class="dashboard">
    <div class="container">
      <h1>Dashboard</h1>
      
      <div v-if="loading" class="loading">Loading...</div>
      
      <div v-else>
        <!-- Student Dashboard -->
        <div v-if="user?.role === 'student'">
          <div class="grid" style="margin-bottom: 30px;">
            <div class="stat-card">
              <h3>{{ statistics.total_attempts || 0 }}</h3>
              <p>Total Attempts</p>
            </div>
            <div class="stat-card">
              <h3>{{ statistics.average_score || 0 }}%</h3>
              <p>Average Score</p>
            </div>
            <div class="stat-card">
              <h3>{{ statistics.completed_attempts || 0 }}</h3>
              <p>Completed Quizzes</p>
            </div>
            <div class="stat-card">
              <h3>{{ statistics.recent_activity_count || 0 }}</h3>
              <p>Recent Activity (7 days)</p>
            </div>
          </div>
          
          <div class="card">
            <h2>Subject Performance</h2>
            <div v-if="subjectPerformance.length > 0">
              <PerformanceChart
                type="bar"
                :data="subjectChartData"
                :options="{ plugins: { title: { display: true, text: 'Performance by Subject' } } }"
              />
            </div>
            <p v-else>No performance data yet</p>
          </div>
          
          <div class="card" v-if="recentAttempts.length > 0">
            <h2>Score Trend</h2>
            <PerformanceChart
              type="line"
              :data="scoreTrendData"
              :options="{ plugins: { title: { display: true, text: 'Recent Quiz Scores' } } }"
            />
          </div>
          
          <div class="card">
            <h2>Recent Quiz Attempts</h2>
            <div v-if="recentAttempts.length > 0">
              <div 
                v-for="attempt in recentAttempts" 
                :key="attempt.id"
                style="margin-bottom: 12px; padding: 12px; background: #f8f9fa; border-radius: 8px;"
              >
                <div>
                  <strong>Score:</strong> {{ attempt.percentage }}% | 
                  <strong>Date:</strong> {{ formatDate(attempt.completed_at) }}
                </div>
              </div>
            </div>
            <p v-else>No quiz attempts yet</p>
          </div>
          
          <div class="card">
            <h2>Learning Paths</h2>
            <button @click="generateLearningPath" class="btn btn-primary" style="margin-bottom: 20px;">
              Generate Personalized Learning Path
            </button>
            <div v-if="learningPaths.length > 0">
              <div 
                v-for="path in learningPaths" 
                :key="path.id"
                style="margin-bottom: 16px; padding: 16px; background: #f8f9fa; border-radius: 8px;"
              >
                <h3>{{ path.title }}</h3>
                <p>{{ path.description }}</p>
                <div style="margin-top: 12px;">
                  <div 
                    v-for="item in path.items" 
                    :key="item.id"
                    style="padding: 8px; margin: 4px 0; background: white; border-radius: 4px;"
                  >
                    {{ item.order }}. {{ item.title }} - 
                    <span :style="{ color: item.status === 'completed' ? 'green' : 'orange' }">
                      {{ item.status }}
                    </span>
                  </div>
                </div>
              </div>
            </div>
            <p v-else>No learning paths yet. Generate one to get started!</p>
          </div>
        </div>
        
        <!-- Teacher Dashboard -->
        <div v-else-if="user?.role === 'teacher'">
          <div class="grid" style="margin-bottom: 30px;">
            <div class="stat-card">
              <h3>{{ statistics.total_quizzes || 0 }}</h3>
              <p>Total Quizzes</p>
            </div>
            <div class="stat-card">
              <h3>{{ statistics.total_students || 0 }}</h3>
              <p>Total Students</p>
            </div>
            <div class="stat-card">
              <h3>{{ statistics.total_attempts || 0 }}</h3>
              <p>Total Attempts</p>
            </div>
            <div class="stat-card">
              <h3>{{ statistics.average_performance || 0 }}%</h3>
              <p>Average Performance</p>
            </div>
          </div>
          
          <div class="card">
            <h2>My Quizzes</h2>
            <div v-if="quizzes.length > 0">
              <div 
                v-for="quiz in quizzes" 
                :key="quiz.id"
                style="margin-bottom: 16px; padding: 16px; background: #f8f9fa; border-radius: 8px;"
              >
                <h3>{{ quiz.title }}</h3>
                <p>{{ quiz.description }}</p>
                <div style="margin-top: 8px;">
                  Subject: {{ quiz.subject }} | Grade: {{ quiz.grade_level }} | 
                  Questions: {{ quiz.question_count }}
                </div>
              </div>
            </div>
            <p v-else>No quizzes created yet</p>
          </div>
          
          <div class="card">
            <h2>Quiz Performance</h2>
            <div v-if="quizPerformance.length > 0">
              <PerformanceChart
                type="bar"
                :data="quizPerformanceChartData"
                :options="{ plugins: { title: { display: true, text: 'Average Scores by Quiz' } } }"
              />
            </div>
            <p v-else>No performance data yet</p>
          </div>
          
          <div class="card" v-if="studentClusters.length > 0">
            <h2>Student Clusters (K-means)</h2>
            <div v-for="cluster in studentClusters" :key="cluster.cluster_id" style="margin-bottom: 20px;">
              <h3>{{ cluster.name }} ({{ cluster.student_count }} students)</h3>
              <div v-if="cluster.stats">
                <p>Average Score: {{ (cluster.stats.avg_score * 100).toFixed(1) }}%</p>
                <p>Average Attempts: {{ cluster.stats.avg_attempts.toFixed(1) }}</p>
              </div>
              <div class="student-list">
                <span v-for="student in cluster.students" :key="student.id" class="student-tag">
                  {{ student.username }}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue'
import { useAuthStore } from '../store/auth'
import api from '../services/api'
import PerformanceChart from '../components/PerformanceChart.vue'

export default {
  name: 'Dashboard',
  setup() {
    const authStore = useAuthStore()
    const user = ref(authStore.user)
    const loading = ref(true)
    const statistics = ref({})
    const subjectPerformance = ref([])
    const recentAttempts = ref([])
    const learningPaths = ref([])
    const quizzes = ref([])
    const quizPerformance = ref([])
    const studentClusters = ref([])
    
    const loadDashboard = async () => {
      try {
        loading.value = true
        const endpoint = user.value.role === 'student' ? '/dashboard/student' : '/dashboard/teacher'
        const response = await api.get(endpoint)
        
        const data = response.data
        statistics.value = data.statistics || {}
        
        if (user.value.role === 'student') {
          subjectPerformance.value = data.subject_performance || []
          recentAttempts.value = data.recent_attempts || []
          learningPaths.value = data.learning_paths || []
        } else {
          quizzes.value = data.quizzes || []
          quizPerformance.value = data.quiz_performance || []
          studentClusters.value = data.student_clusters || []
        }
      } catch (error) {
        console.error('Error loading dashboard:', error)
      } finally {
        loading.value = false
      }
    }
    
    // Chart data computed properties
    const subjectChartData = computed(() => {
      if (subjectPerformance.value.length === 0) {
        return { labels: [], datasets: [] }
      }
      
      return {
        labels: subjectPerformance.value.map(s => s.subject),
        datasets: [{
          label: 'Average Score (%)',
          data: subjectPerformance.value.map(s => s.average_score),
          backgroundColor: 'rgba(102, 126, 234, 0.6)',
          borderColor: 'rgba(102, 126, 234, 1)',
          borderWidth: 1
        }]
      }
    })
    
    const scoreTrendData = computed(() => {
      if (recentAttempts.value.length === 0) {
        return { labels: [], datasets: [] }
      }
      
      const sortedAttempts = [...recentAttempts.value]
        .sort((a, b) => new Date(a.completed_at) - new Date(b.completed_at))
        .slice(-10) // Last 10 attempts
      
      return {
        labels: sortedAttempts.map(a => formatDate(a.completed_at)),
        datasets: [{
          label: 'Score (%)',
          data: sortedAttempts.map(a => a.percentage),
          borderColor: 'rgba(102, 126, 234, 1)',
          backgroundColor: 'rgba(102, 126, 234, 0.1)',
          tension: 0.4,
          fill: true
        }]
      }
    })
    
    const quizPerformanceChartData = computed(() => {
      if (quizPerformance.value.length === 0) {
        return { labels: [], datasets: [] }
      }
      
      return {
        labels: quizPerformance.value.map(q => q.quiz_title),
        datasets: [{
          label: 'Average Score (%)',
          data: quizPerformance.value.map(q => q.average_score),
          backgroundColor: 'rgba(118, 75, 162, 0.6)',
          borderColor: 'rgba(118, 75, 162, 1)',
          borderWidth: 1
        }]
      }
    })
    
    const generateLearningPath = async () => {
      try {
        const response = await api.post('/ml/generate-learning-path')
        if (response.data) {
          await loadDashboard()
        }
      } catch (error) {
        console.error('Error generating learning path:', error)
        alert('Error generating learning path. Please try again.')
      }
    }
    
    const formatDate = (dateString) => {
      if (!dateString) return 'N/A'
      return new Date(dateString).toLocaleDateString()
    }
    
    onMounted(async () => {
      if (!user.value) {
        await authStore.fetchCurrentUser()
        user.value = authStore.user
      }
      await loadDashboard()
    })
    
    return {
      user,
      loading,
      statistics,
      subjectPerformance,
      recentAttempts,
      learningPaths,
      quizzes,
      quizPerformance,
      studentClusters,
      subjectChartData,
      scoreTrendData,
      quizPerformanceChartData,
      generateLearningPath,
      formatDate
    }
  },
  components: {
    PerformanceChart
  }
}
</script>

<style scoped>
.dashboard {
  padding: 20px 0;
}

.dashboard h1 {
  color: white;
  margin-bottom: 30px;
  font-size: 36px;
}

.dashboard h2 {
  color: #333;
  margin-bottom: 20px;
  font-size: 24px;
}
</style>

