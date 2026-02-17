<template>
  <nav class="navbar">
    <div class="navbar-brand">BrightSteps</div>
    <div class="navbar-nav">
      <router-link to="/dashboard">Dashboard</router-link>
      <router-link to="/quizzes" v-if="user?.role === 'student'">Quizzes</router-link>
      <router-link to="/quiz/create" v-if="user?.role === 'teacher'">Create Quiz</router-link>
      <span v-if="user">{{ user.username }} ({{ user.role }})</span>
      <button @click="handleLogout" class="btn btn-secondary">Logout</button>
    </div>
  </nav>
</template>

<script>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

export default {
  name: 'Navbar',
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    
    const user = computed(() => authStore.user)
    
    const handleLogout = () => {
      authStore.logout()
      router.push('/login')
    }
    
    return {
      user,
      handleLogout
    }
  }
}
</script>


