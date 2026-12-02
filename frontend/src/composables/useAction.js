import { ref } from 'vue'

/**
 * Śledzi stan jednego rodzaju akcji (np. wczytanie wydań, otwarcie paczki): czy trwa i czy skończyła się błędem.
 * Dzięki temu każdy widok obsługuje ładowanie i błąd tak samo, bez kopiowania try/catch.
 */
export function useAction() {
  const isLoading = ref(false)
  const errorMessage = ref('')

  async function run(action, failureMessage) {
    isLoading.value = true
    errorMessage.value = ''
    try {
      return await action()
    } catch (error) {
      console.error(error)
      errorMessage.value = failureMessage
      return null
    } finally {
      isLoading.value = false
    }
  }

  return { isLoading, errorMessage, run }
}
