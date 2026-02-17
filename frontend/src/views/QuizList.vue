<template>
  <div class="quiz-list">
    <div class="container">
      <h1>Available Quizzes</h1>
      
      <div v-if="loading" class="loading">Loading quizzes...</div>
      
      <div v-else>
        <div class="filters" style="margin-bottom: 20px;">
          <select v-model="filters.subject" @change="loadQuizzes" style="margin-right: 10px; padding: 8px;">
            <option value="">All Subjects</option>
            <option value="Math">Math</option>
            <option value="Science">Science</option>
            <option value="English">English</option>
            <option value="History">History</option>
          </select>
        </div>
        
        <div class="grid">
          <div 
            v-for="quiz in quizzes" 
            :key="quiz.id"
            class="card quiz-card"
            @click="startQuiz(quiz.id)"
            style="cursor: pointer; transition: transform 0.2s;"
            @mouseenter="$event.currentTarget.style.transform = 'translateY(-4px)'"
            @mouseleave="$event.currentTarget.style.transform = 'translateY(0)'"
          >
            <h3>{{ quiz.title }}</h3>
            <p>{{ quiz.description }}</p>
            <div style="margin-top: 16px; color: #666;">
              <div>Subject: {{ quiz.subject }}</div>
              <div>Grade: {{ quiz.grade_level }}</div>
              <div>Questions: {{ quiz.question_count }}</div>
              <div v-if="quiz.time_limit">Time Limit: {{ quiz.time_limit }} minutes</div>
            </div>
            <button class="btn btn-primary" style="margin-top: 16px; width: 100%;">
              Start Quiz
            </button>
          </div>
        </div>
        
        <p v-if="quizzes.length === 0" style="text-align: center; color: white; padding: 40px;">
          No quizzes available
        </p>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

export default {
  name: 'QuizList',
  setup() {
    const router = useRouter()
    const quizzes = ref([])
    const loading = ref(true)
    const filters = ref({
      subject: ''
    })
    
    const loadQuizzes = async () => {
      try {
        loading.value = true
        const params = {}
        if (filters.value.subject) {
          params.subject = filters.value.subject
        }
        
        const response = await api.get('/quiz/list', { params })
        quizzes.value = response.data.quizzes || []
      } catch (error) {
        console.error('Error loading quizzes:', error)
      } finally {
        loading.value = false
      }
    }
    
    const startQuiz = (quizId) => {
      router.push(`/quiz/${quizId}`)
    }
    
    onMounted(() => {
      loadQuizzes()
    })
    
    return {
      quizzes,
      loading,
      filters,
      loadQuizzes,
      startQuiz
    }
  }
}
</script>

<style scoped>
.quiz-list h1 {
  color: white;
  margin-bottom: 30px;
  font-size: 36px;
}

.quiz-card {
  transition: box-shadow 0.2s;
}

.quiz-card:hover {
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
}
</style>


