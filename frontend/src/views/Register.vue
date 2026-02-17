<template>
  <div class="register-container">
    <div class="register-card">
      <h1>BrightSteps</h1>
      <h2>Create Your Account</h2>
      
      <div v-if="error" class="error">{{ error }}</div>
      
      <form @submit.prevent="handleRegister">
        <div class="input-group">
          <label>Username</label>
          <input 
            type="text" 
            v-model="formData.username" 
            required 
            placeholder="Choose a username"
          />
        </div>
        
        <div class="input-group">
          <label>Email</label>
          <input 
            type="email" 
            v-model="formData.email" 
            required 
            placeholder="Enter your email"
          />
        </div>
        
        <div class="input-group">
          <label>Password</label>
          <input 
            type="password" 
            v-model="formData.password" 
            required 
            placeholder="Create a password"
          />
        </div>
        
        <div class="input-group">
          <label>Role</label>
          <select v-model="formData.role" required>
            <option value="student">Student</option>
            <option value="teacher">Teacher</option>
            <option value="parent">Parent</option>
          </select>
        </div>
        
        <div class="input-group" v-if="formData.role === 'student'">
          <label>Grade Level</label>
          <select v-model.number="formData.grade_level">
            <option :value="null">Select grade</option>
            <option v-for="grade in [1,2,3,4,5,6,7,8,9,10,11,12]" :key="grade" :value="grade">
              Grade {{ grade }}
            </option>
          </select>
        </div>
        
        <button type="submit" class="btn btn-primary" :disabled="loading">
          {{ loading ? 'Registering...' : 'Register' }}
        </button>
      </form>
      
      <p class="login-link">
        Already have an account? 
        <router-link to="/login">Login here</router-link>
      </p>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

export default {
  name: 'Register',
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    
    const formData = ref({
      username: '',
      email: '',
      password: '',
      role: 'student',
      grade_level: null
    })
    
    const error = ref('')
    const loading = ref(false)
    
    const handleRegister = async () => {
      error.value = ''
      loading.value = true
      
      const result = await authStore.register(formData.value)
      
      if (result.success) {
        await authStore.fetchCurrentUser()
        router.push('/dashboard')
      } else {
        error.value = result.error
      }
      
      loading.value = false
    }
    
    return {
      formData,
      error,
      loading,
      handleRegister
    }
  }
}
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 20px;
}

.register-card {
  background: white;
  border-radius: 16px;
  padding: 40px;
  width: 100%;
  max-width: 450px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
}

.register-card h1 {
  color: #667eea;
  font-size: 32px;
  margin-bottom: 8px;
  text-align: center;
}

.register-card h2 {
  color: #333;
  font-size: 24px;
  margin-bottom: 32px;
  text-align: center;
  font-weight: 400;
}

.login-link {
  text-align: center;
  margin-top: 24px;
  color: #666;
}

.login-link a {
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
}

.login-link a:hover {
  text-decoration: underline;
}
</style>

