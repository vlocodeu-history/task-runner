<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 dark:from-gray-900 dark:to-gray-800 text-gray-800 dark:text-gray-100 font-sans">
    <nav class="sticky top-0 z-50 backdrop-blur-lg bg-white/70 dark:bg-gray-900/80 border-b border-gray-200 dark:border-gray-700 shadow-sm">
      <div class="container mx-auto px-6 py-4 flex justify-between items-center">
        <NuxtLink to="/" class="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 transition-all">
          TaskRunner
        </NuxtLink>
        <div class="space-x-6">
          <NuxtLink to="/" class="font-medium hover:text-blue-600 dark:hover:text-blue-400 transition-colors">Tasks</NuxtLink>
          <NuxtLink to="/login" class="font-medium hover:text-blue-600 dark:hover:text-blue-400 transition-colors">Login</NuxtLink>
          <NuxtLink to="/register" class="px-4 py-2 rounded-full bg-blue-600 text-white font-medium hover:bg-blue-700 transition-all shadow-md hover:shadow-lg">Get Started</NuxtLink>
        </div>
      </div>
    </nav>
    <main class="container mx-auto px-6 py-8">
      <slot />
    </main>
  </div>
</template>
