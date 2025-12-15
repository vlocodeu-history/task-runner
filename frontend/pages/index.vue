<script setup lang="ts">
import { reactive } from 'vue'

definePageMeta({
  middleware: 'auth'
})

const store = useTaskStore()
const authStore = useAuthStore()
const router = useRouter()

onMounted(async () => {
  await store.fetchTasks()

  // Poll every 5 seconds
  setInterval(() => {
    store.fetchTasks()
  }, 5000)
})

const form = reactive({
  name: '',
  type: 'notification',
  execution_time: 8
})

const submit = async () => {
  if (!form.name.trim()) {
    alert('Please enter a task name')
    return
  }
  await store.createTask(form)
  form.name = ''
}

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <div class="max-w-5xl mx-auto space-y-8">
    <!-- Header with Logout -->
    <div class="flex justify-between items-center">
      <h1 class="text-4xl font-extrabold text-gray-900 dark:text-white">Dashboard</h1>
      <button 
        @click="handleLogout"
        class="px-4 py-2 bg-red-500 text-white rounded-lg font-medium hover:bg-red-600 transition-colors flex items-center"
      >
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
        </svg>
        Logout
      </button>
    </div>

    <!-- Create Task Card -->
    <div class="bg-white dark:bg-gray-800 rounded-2xl shadow-lg border border-gray-100 dark:border-gray-700 p-6">
      <h2 class="text-xl font-bold mb-6 flex items-center">
        <span class="w-8 h-8 rounded-lg bg-blue-100 dark:bg-blue-900/30 text-blue-600 flex items-center justify-center mr-3">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path></svg>
        </span>
        Create New Task
      </h2>

      <div class="grid grid-cols-1 md:grid-cols-12 gap-4">
          <div class="md:col-span-5">
              <input v-model="form.name" placeholder="Task name" class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-blue-500 outline-none transition-all" />
          </div>
          <div class="md:col-span-3">
              <select v-model="form.type" class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-blue-500 outline-none transition-all appearance-none cursor-pointer">
                <option value="notification">Notification</option>
                <option value="processing">Processing</option>
              </select>
          </div>
          <div class="md:col-span-2">
              <input
                v-model.number="form.execution_time"
                type="number"
                min="1"
                max="60"
                class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-blue-500 outline-none transition-all"
                placeholder="Secs"
              />
          </div>
          <div class="md:col-span-2">
              <button @click="submit" class="w-full h-full bg-slate-900 dark:bg-blue-600 text-white rounded-xl font-medium hover:opacity-90 transition-opacity flex items-center justify-center">
                Create
              </button>
          </div>
      </div>
    </div>

    <!-- Task List -->
    <div>
      <h2 class="text-xl font-bold mb-4 flex items-center">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 dark:bg-emerald-900/30 text-emerald-600 flex items-center justify-center mr-3">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path></svg>
        </span>
        Recent Tasks
      </h2>

      <div v-if="store.loading" class="flex justify-center py-10 text-gray-400">
        <svg class="animate-spin h-8 w-8 text-blue-500" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
      </div>

      <ul v-else class="space-y-3">
        <li
          v-for="task in store.tasks"
          :key="task.id"
          class="bg-white dark:bg-gray-800 border border-gray-100 dark:border-gray-700 p-5 rounded-2xl flex justify-between items-center hover:shadow-md transition-shadow"
        >
          <div class="flex items-center space-x-4">
            <div :class="{
                'bg-yellow-100 text-yellow-600': task.status === 'Pending',
                'bg-blue-100 text-blue-600': task.status === 'Running',
                'bg-green-100 text-green-600': task.status === 'Completed',
                'bg-red-100 text-red-600': task.status === 'Failed'
            }" class="px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider">
                {{ task.status }}
            </div>
            <div>
                <p class="font-bold text-gray-800 dark:text-gray-200">{{ task.name }}</p>
                <p class="text-xs text-gray-500">{{ task.type }} • {{ task.execution_time }}s</p>
            </div>
          </div>

          <NuxtLink
            :to="`/tasks/${task.id}`"
            class="text-sm font-medium text-gray-400 hover:text-blue-600 transition-colors flex items-center"
          >
            Details
            <svg class="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path></svg>
          </NuxtLink>
            <button
                @click="store.deleteTask(task.id)"
                class="ml-4 text-sm font-medium text-red-400 hover:text-red-600 transition-colors flex items-center"
            >
                Delete
                <svg class="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
            </button>
        </li>
      </ul>
    </div>
  </div>
</template>
