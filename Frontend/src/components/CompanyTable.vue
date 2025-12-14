<template>
  <div class="card" v-if="data.length">
    <h3>Hasil Clustering</h3>

    <table>
      <thead>
        <tr>
          <th>Nama Perusahaan</th>
          <th>Cluster</th>
          <th>Kategori</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="d in data" :key="d.nama">
          <td>{{ d.nama }}</td>
          <td>{{ d.cluster }}</td>
          <td>
            <span :class="badgeClass(d.kategori)">
              {{ d.kategori }}
            </span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
export default {
  props: ["data"],
  methods: {
    badgeClass(kategori) {
      return {
        badge: true,
        stabil: kategori === "Stabil",
        sedang: kategori === "Sedang",
        tidak: kategori === "Kurang Stabil"
      };
    }
  }
};
</script>

<style scoped>
.card {
  margin-top: 20px;
  padding: 20px;
  border-radius: 12px;
  background: #ffffff;
  box-shadow: 0 4px 10px rgba(0,0,0,.08);
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 12px;
  border-bottom: 1px solid #e5e7eb;
  text-align: left;
}

th {
  background: #f3f4f6;
}

.badge {
  padding: 6px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;
}

.stabil {
  background: #dcfce7;
  color: #166534;
}

.sedang {
  background: #fef9c3;
  color: #854d0e;
}

.tidak {
  background: #fee2e2;
  color: #991b1b;
}
</style>
