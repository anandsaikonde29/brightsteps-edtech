<template>
  <div class="quiz">
    <div class="container">
      <div v-if="loading" class="loading">Loading quiz...</div>
      
      <div v-else-if="quiz">
        <div class="card">
          <h1>{{ quiz.title }}</h1>
          <p>{{ quiz.description }}</p>
          
          <div v-if="!submitted" class="quiz-content">
            <div 
              v-for="(question, index) in sortedQuestions" 
              :key="question.id"
              class="question-card"
            >
              <h3>Question {{ index + 1 }}</h3>
              <p class="question-text">{{ question.question_text }}</p>
              
              <div class="options">
                <label 
                  v-for="option in sortedOptions(question.options)" 
                  :key="option.id"
                  class="option-label"
                  :class="{ selected: selectedAnswers[question.id] === option.id }"
                >
                  <input 
                    type="radio" 
                    :name="`question-${question.id}`"
                    :value="option.id"
                    v-model="selectedAnswers[question.id]"
                  />
                  {{ option.option_text }}
                </label>
              </div>
              
              <button 
                @click="getExplanation(question.id)" 
                class="btn btn-secondary"
                style="margin-top: 12px;"
              >
                Get Explanation
              </button>
              
              <div v-if="explanations[question.id]" class="explanation">
                {{ explanations[question.id] }}
              </div>
            </div>
            
            <button @click="submitQuiz" class="btn btn-success" style="margin-top: 24px; width: 100%;">
              Submit Quiz
            </button>
          </div>
          
          <div v-else class="results">
            <h2>Quiz Results</h2>
            <div class="stat-card" style="margin-bottom: 20px;">
              <h3>{{ attempt.percentage }}%</h3>
              <p>Your Score</p>
            </div>
            
            <div style="margin-top: 24px;">
              <h3>Review Your Answers</h3>
              <div 
                v-for="(question, index) in sortedQuestions" 
                :key="question.id"
                class="question-review"
              >
                <h4>Question {{ index + 1 }}</h4>
                <p>{{ question.question_text }}</p>
                <div v-for="option in sortedOptions(question.options)" :key="option.id">
                  <span 
                    :style="{ 
                      color: option.is_correct ? 'green' : 
                             (selectedAnswers[question.id] === option.id ? 'red' : 'black'),
                      fontWeight: option.is_correct || selectedAnswers[question.id] === option.id ? 'bold' : 'normal'
                    }"
                  >
                    {{ option.option_text }}
                    <span v-if="option.is_correct"> ✓</span>
                    <span v-if="selectedAnswers[question.id] === option.id && !option.is_correct"> ✗</span>
                  </span>
                </div>
              </div>
            </div>
            
            <button @click="$router.push('/dashboard')" class="btn btn-primary" style="margin-top: 24px;">
              Back to Dashboard
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'

export default {
  name: 'Quiz',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const quiz = ref(null)
    const loading = ref(true)
    const selectedAnswers = ref({})
    const submitted = ref(false)
    const attempt = ref(null)
    const explanations = ref({})
    const startedAt = ref(null)
    
    const sortedQuestions = computed(() => {
      if (!quiz.value?.questions) return []
      return [...quiz.value.questions].sort((a, b) => (a.order ?? 0) - (b.order ?? 0))
    })
    
    const sortedOptions = (options) => {
      if (!options) return []
      return [...options].sort((a, b) => (a.order ?? 0) - (b.order ?? 0))
    }
    
    const loadQuiz = async () => {
      try {
        loading.value = true
        const response = await api.get(`/quiz/${route.params.id}`)
        quiz.value = response.data.quiz
        startedAt.value = new Date().toISOString()
      } catch (error) {
        console.error('Error loading quiz:', error)
        alert('Error loading quiz')
        router.push('/quizzes')
      } finally {
        loading.value = false
      }
    }
    
    const submitQuiz = async () => {
      try {
        const answers = Object.keys(selectedAnswers).map(questionId => ({
          question_id: parseInt(questionId),
          selected_option_id: selectedAnswers[questionId] ? parseInt(selectedAnswers[questionId]) : null
        }))
        
        const response = await api.post(`/quiz/${route.params.id}/attempt`, {
          answers,
          started_at: startedAt.value
        })
        
        attempt.value = response.data.attempt
        submitted.value = true
        
        // Reload quiz to get correct answers
        await loadQuiz()
      } catch (error) {
        console.error('Error submitting quiz:', error)
        alert('Error submitting quiz')
      }
    }
    
    const getExplanation = async (questionId) => {
      try {
        const response = await api.post('/openai/explain-question', {
          question_id: questionId
        })
        explanations.value[questionId] = response.data.explanation
      } catch (error) {
        console.error('Error getting explanation:', error)
        alert('Error getting explanation')
      }
    }
    
    onMounted(() => {
      loadQuiz()
    })
    
    return {
      quiz,
      loading,
      selectedAnswers,
      submitted,
      attempt,
      explanations,
      sortedQuestions,
      sortedOptions,
      submitQuiz,
      getExplanation
    }
  }
}
</script>

<style scoped>
.quiz {
  padding: 20px 0;
}

.quiz h1 {
  color: #333;
  margin-bottom: 12px;
}

.question-card {
  margin-bottom: 32px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 8px;
}

.question-text {
  font-size: 18px;
  font-weight: 600;
  margin: 16px 0;
  color: #333;
}

.options {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.option-label {
  display: flex;
  align-items: center;
  padding: 12px;
  background: white;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
}

.option-label:hover {
  border-color: #667eea;
  background: #f0f4ff;
}

.option-label.selected {
  border-color: #667eea;
  background: #e8edff;
}

.option-label input {
  margin-right: 12px;
}

.explanation {
  margin-top: 16px;
  padding: 16px;
  background: #fff3cd;
  border-left: 4px solid #ffc107;
  border-radius: 4px;
  color: #856404;
}

.results {
  text-align: center;
}

.question-review {
  margin-bottom: 24px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 8px;
  text-align: left;
}

.question-review h4 {
  margin-bottom: 12px;
  color: #333;
}
</style>


