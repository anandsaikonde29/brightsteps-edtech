<template>
  <div class="create-quiz">
    <div class="container">
      <h1>Create New Quiz</h1>
      
      <div class="card">
        <form @submit.prevent="submitQuiz">
          <div class="input-group">
            <label>Quiz Title</label>
            <input v-model="quizData.title" required placeholder="Enter quiz title" />
          </div>
          
          <div class="input-group">
            <label>Description</label>
            <textarea v-model="quizData.description" rows="3" placeholder="Enter quiz description"></textarea>
          </div>
          
          <div class="input-group">
            <label>Subject</label>
            <select v-model="quizData.subject" required>
              <option value="">Select subject</option>
              <option value="Math">Math</option>
              <option value="Science">Science</option>
              <option value="English">English</option>
              <option value="History">History</option>
            </select>
          </div>
          
          <div class="input-group">
            <label>Grade Level</label>
            <select v-model.number="quizData.grade_level" required>
              <option :value="null">Select grade</option>
              <option v-for="grade in [1,2,3,4,5,6,7,8,9,10,11,12]" :key="grade" :value="grade">
                Grade {{ grade }}
              </option>
            </select>
          </div>
          
          <div class="input-group">
            <label>Time Limit (minutes, optional)</label>
            <input type="number" v-model.number="quizData.time_limit" min="1" />
          </div>
          
          <h2 style="margin-top: 32px; margin-bottom: 20px;">Questions</h2>
          
          <div 
            v-for="(question, qIndex) in quizData.questions" 
            :key="qIndex"
            class="question-form"
          >
            <div class="card" style="background: #f8f9fa;">
              <h3>Question {{ qIndex + 1 }}</h3>
              
              <div class="input-group">
                <label>Question Text</label>
                <textarea v-model="question.question_text" required rows="2"></textarea>
              </div>
              
              <div class="input-group">
                <label>Points</label>
                <input type="number" v-model.number="question.points" min="1" required />
              </div>
              
              <h4>Options</h4>
              <div 
                v-for="(option, oIndex) in question.options" 
                :key="oIndex"
                class="option-form"
              >
                <input 
                  type="text" 
                  v-model="option.option_text" 
                  required 
                  placeholder="Option text"
                  style="flex: 1; margin-right: 12px;"
                />
                <label style="display: flex; align-items: center; gap: 8px;">
                  <input 
                    type="radio" 
                    :name="`correct-${qIndex}`"
                    :value="oIndex"
                    v-model="question.correct_option"
                  />
                  Correct Answer
                </label>
              </div>
              
              <button 
                type="button" 
                @click="removeQuestion(qIndex)" 
                class="btn btn-secondary"
                style="margin-top: 12px;"
              >
                Remove Question
              </button>
            </div>
          </div>
          
          <button 
            type="button" 
            @click="addQuestion" 
            class="btn btn-secondary"
            style="margin-top: 20px;"
          >
            Add Question
          </button>
          
          <button 
            type="submit" 
            class="btn btn-primary"
            style="margin-top: 24px; width: 100%;"
            :disabled="loading"
          >
            {{ loading ? 'Creating...' : 'Create Quiz' }}
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

export default {
  name: 'CreateQuiz',
  setup() {
    const router = useRouter()
    const loading = ref(false)
    
    const quizData = ref({
      title: '',
      description: '',
      subject: '',
      grade_level: null,
      time_limit: null,
      questions: [
        {
          question_text: '',
          question_type: 'multiple_choice',
          points: 1,
          order: 0,
          correct_option: null,
          options: [
            { option_text: '', is_correct: false, order: 0 },
            { option_text: '', is_correct: false, order: 1 },
            { option_text: '', is_correct: false, order: 2 },
            { option_text: '', is_correct: false, order: 3 }
          ]
        }
      ]
    })
    
    const addQuestion = () => {
      quizData.value.questions.push({
        question_text: '',
        question_type: 'multiple_choice',
        points: 1,
        order: quizData.value.questions.length,
        correct_option: null,
        options: [
          { option_text: '', is_correct: false, order: 0 },
          { option_text: '', is_correct: false, order: 1 },
          { option_text: '', is_correct: false, order: 2 },
          { option_text: '', is_correct: false, order: 3 }
        ]
      })
    }
    
    const removeQuestion = (index) => {
      quizData.value.questions.splice(index, 1)
      // Update order
      quizData.value.questions.forEach((q, i) => {
        q.order = i
      })
    }
    
    const submitQuiz = async () => {
      try {
        loading.value = true
        
        // Format questions for API
        const formattedQuestions = quizData.value.questions.map((q, qIndex) => {
          const correctIndex = q.correct_option
          return {
            question_text: q.question_text,
            question_type: q.question_type,
            points: q.points,
            order: qIndex,
            options: q.options.map((opt, oIndex) => ({
              option_text: opt.option_text,
              is_correct: oIndex === correctIndex,
              order: oIndex
            }))
          }
        })
        
        const payload = {
          title: quizData.value.title,
          description: quizData.value.description,
          subject: quizData.value.subject,
          grade_level: quizData.value.grade_level,
          time_limit: quizData.value.time_limit,
          questions: formattedQuestions
        }
        
        const response = await api.post('/quiz/create', payload)
        
        if (response.data) {
          alert('Quiz created successfully!')
          router.push('/dashboard')
        }
      } catch (error) {
        console.error('Error creating quiz:', error)
        alert('Error creating quiz: ' + (error.response?.data?.error || 'Unknown error'))
      } finally {
        loading.value = false
      }
    }
    
    return {
      quizData,
      loading,
      addQuestion,
      removeQuestion,
      submitQuiz
    }
  }
}
</script>

<style scoped>
.create-quiz {
  padding: 20px 0;
}

.create-quiz h1 {
  color: white;
  margin-bottom: 30px;
  font-size: 36px;
}

.question-form {
  margin-bottom: 24px;
}

.option-form {
  display: flex;
  align-items: center;
  margin-bottom: 12px;
  gap: 12px;
}
</style>

