    <script setup lang="ts">
    import { ref, onMounted, watch } from 'vue'
    import { FlexRender, tableFeatures, useTable } from '@tanstack/vue-table'
    import { apiFetch } from '../api'

    const features = tableFeatures({})
    const items = ref([])
    const columns = [
        { header: 'Product', accessorKey: 'product_name' },
        { header: 'Quantity', accessorKey: 'quantity' },
        { header: 'Unit Price', accessorKey: 'unit_price' },
        { header: 'Purchase Date', accessorKey: 'purchase_date' },
        { header: 'From Purchase', accessorKey: 'purchase' }
    ]

    const table = useTable({
        data: items,
        columns,
        features
    })

    const page = ref(1)
    const totalCount = ref(0)
    const hasNext = ref(false)
    const hasPrevious = ref(false)
    const searchValue = ref('')

    async function fetchItems() {
        const params = new URLSearchParams({ page: page.value.toString() })
        if (searchValue.value) {
            params.set('search', searchValue.value)
        }
        const response = await apiFetch(`/purchased-items/?${params.toString()}`)
        if (!response.ok) return
        const data = await response.json()
        items.value = data.results
        totalCount.value = data.count
        hasNext.value = !!data.next
        hasPrevious.value = !!data.previous
    }

    function nextPage() {
        if (hasNext.value) page.value++
    }
    function prevPage() {
        if (hasPrevious.value) page.value--
    }

    watch([searchValue, page], fetchItems)
    onMounted(fetchItems)
    </script>

    <template>
      <div class="card bg-base-100 shadow-sm w-full">
        <div class="card-body">
          <div class="flex items-center justify-between gap-2 mb-4">
            <h2 class="text-lg font-bold text-gray-500">Purchased Items</h2>

            <label class="input">
              <svg class="h-[1em] opacity-50" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
                <g stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" fill="none" stroke="currentColor">
                  <circle cx="11" cy="11" r="8"></circle>
                  <path d="m21 21-4.3-4.3"></path>
                </g>
              </svg>
              <input v-model="searchValue" type="search" placeholder="Search products..." />
            </label>
          </div>

          <div class="relative overflow-auto" style="max-height: clamp(200px, calc(100vh - 348px), 900px)">
            <table class="table table-zebra text-sm">
              <thead>
                <tr v-for="headerGroup in table.getHeaderGroups()" :key="headerGroup.id">
                  <th
                    v-for="header in headerGroup.headers"
                    :key="header.id"
                    class="sticky top-0 bg-base-100 z-10"
                  >
                    <FlexRender v-if="!header.isPlaceholder" :header="header" />
                  </th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="row in table.getRowModel().rows" :key="row.id" class="hover:bg-base-200">
                  <td v-for="cell in row.getAllCells()" :key="cell.id">
                    <FlexRender :cell="cell" />
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="flex items-center justify-end gap-4 mt-4">
            <button class="btn btn-sm btn-warning" :disabled="!hasPrevious" @click="prevPage">Previous</button>
            <span>Page {{ page }} ({{ totalCount }} total)</span>
            <button class="btn btn-sm btn-warning" :disabled="!hasNext" @click="nextPage">Next</button>
          </div>
        </div>
      </div>
    </template>