<script setup lang="ts">
import { useTaskStore } from '~/stores/tasks'

definePageMeta({
  middleware: 'auth'
})

const route = useRoute()
const router = useRouter()
const store = useTaskStore()
const task = ref<any>(null)
const config = useRuntimeConfig()
const isEditing = ref(false)
const editForm = reactive({
    name: '',
    type: ''
})
let pollInterval: any = null

const fetchTask = async () => {
  try {
    task.value = await $fetch(`${config.public.apiBase}/tasks/${route.params.id}`)
  } catch (e: any) {
    if (e.response?.status === 404) {
      clearInterval(pollInterval)
      router.push('/')
    }
  }
}

const startEdit = () => {
    editForm.name = task.value.name
    editForm.type = task.value.type
    isEditing.value = true
}

const saveEdit = async () => {
    await store.updateTask(task.value.id, {
        name: editForm.name,
        type: editForm.type
    })
    isEditing.value = false
    await fetchTask()
}

const deleteTask = async () => {
    if(confirm('Are you sure you want to delete this task?')) {
        clearInterval(pollInterval)
        await store.deleteTask(task.value.id)
        router.push('/')
    }
}

onMounted(() => {
  fetchTask()
  pollInterval = setInterval(fetchTask, 5000)
})

onUnmounted(() => {
    clearInterval(pollInterval)
})
</script>

<template>
  <div class="max-w-3xl mx-auto">
    <div class="mb-6 flex justify-between items-center">
      <NuxtLink to="/" class="inline-flex items-center text-sm font-medium text-gray-500 hover:text-blue-600 transition-colors">
        <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path></svg>
        Back to Dashboard
      </NuxtLink>
      
      <div v-if="task && !isEditing" class="flex space-x-3">
          <button @click="startEdit" class="px-4 py-2 bg-blue-100 text-blue-600 rounded-lg text-sm font-bold hover:bg-blue-200 transition-colors">Edit</button>
          <button @click="deleteTask" class="px-4 py-2 bg-red-100 text-red-600 rounded-lg text-sm font-bold hover:bg-red-200 transition-colors">Delete</button>
      </div>
    </div>

    <div v-if="task" class="bg-white dark:bg-gray-800 rounded-2xl shadow-xl border border-gray-100 dark:border-gray-700 overflow-hidden">
      <!-- Edit Form -->
      <div v-if="isEditing" class="p-8">
          <h2 class="text-xl font-bold mb-6">Edit Task</h2>
          <div class="space-y-4">
              <div>
                  <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Name</label>
                  <input v-model="editForm.name" class="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-transparent" />
              </div>
              <div>
                   <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Type</label>
                   <select v-model="editForm.type" class="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-transparent">
                        <option value="notification">Notification</option>
                        <option value="processing">Processing</option>
                   </select>
              </div>
              <div class="flex space-x-3 pt-4">
                  <button @click="saveEdit" class="px-6 py-2 bg-emerald-500 text-white rounded-lg font-bold hover:bg-emerald-600">Save</button>
                  <button @click="isEditing = false" class="px-6 py-2 bg-gray-200 text-gray-700 rounded-lg font-bold hover:bg-gray-300">Cancel</button>
              </div>
          </div>
      </div>

      <!-- Detail View -->
      <div v-else>
        <div class="p-8 border-b border-gray-100 dark:border-gray-700 bg-gradient-to-r from-gray-50 to-white dark:from-gray-800 dark:to-gray-800/50">
            <div class="flex justify-between items-start">
                <div>
                    <h1 class="text-3xl font-bold text-gray-900 dark:text-white mb-2">{{ task.name }}</h1>
                    <div class="flex items-center space-x-3">
                        <span :class="{
                            'bg-yellow-100 text-yellow-700 border-yellow-200': task.status === 'Pending',
                            'bg-blue-100 text-blue-700 border-blue-200': task.status === 'Running',
                            'bg-emerald-100 text-emerald-700 border-emerald-200': task.status === 'Completed',
                            'bg-red-100 text-red-700 border-red-200': task.status === 'Failed'
                        }" class="px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider border">
                            {{ task.status }}
                        </span>
                        <span class="text-sm text-gray-500 font-medium">{{ task.type }}</span>
                    </div>
                </div>
                <div class="text-right">
                    <p class="text-sm text-gray-500">Execution Time</p>
                    <p class="text-2xl font-mono font-bold text-gray-800 dark:text-gray-200">{{ task.execution_time }}s</p>
                </div>
            </div>
        </div>

        <div class="p-8 space-y-6">
            <div class="grid grid-cols-2 gap-6">
                <div class="p-4 rounded-xl bg-gray-50 dark:bg-gray-900 border border-gray-200 dark:border-gray-700">
                    <p class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Task ID</p>
                    <p class="font-mono text-sm text-gray-700 dark:text-gray-300 break-all">{{ task.id }}</p>
                </div>
                <div class="p-4 rounded-xl bg-gray-50 dark:bg-gray-900 border border-gray-200 dark:border-gray-700">
                    <p class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Attempts</p>
                    <p class="font-mono text-sm text-gray-700 dark:text-gray-300">{{ task.attempts }}</p>
                </div>
            </div>

            <div>
                <p class="text-sm font-bold text-gray-700 dark:text-gray-300 mb-3 flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path></svg>
                    Execution Logs
                </p>
                <div class="bg-gray-900 rounded-xl p-4 overflow-x-auto shadow-inner">
                    <pre class="font-mono text-xs text-emerald-400 leading-relaxed">{{ task.logs || 'No logs available...' }}</pre>
                </div>
            </div>
        </div>
      </div>
    </div>
    
    <div v-else class="flex justify-center py-20">
        <div class="flex flex-col items-center text-gray-400 animate-pulse">
            <div class="w-16 h-16 bg-gray-200 dark:bg-gray-700 rounded-full mb-4"></div>
            <div class="h-4 w-32 bg-gray-200 dark:bg-gray-700 rounded mb-2"></div>
            <div class="h-3 w-24 bg-gray-200 dark:bg-gray-700 rounded"></div>
        </div>
    </div>
  </div>
</template>
