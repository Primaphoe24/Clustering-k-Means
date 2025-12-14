<template>
  <div class="card">
    <h3>Upload Data Perusahaan (CSV)</h3>

    <input type="file" accept=".csv" @change="onChange" />

    <button :disabled="!file" @click="upload">
      {{ loading ? "Memproses..." : "Proses Clustering" }}
    </button>
  </div>
</template>

<script>
export default {
  data() {
    return {
      file: null,
      loading: false
    };
  },
  methods: {
    onChange(e) {
      this.file = e.target.files[0];
    },
    async upload() {
      this.loading = true;

      const fd = new FormData();
      fd.append("file", this.file);

      const res = await fetch("http://127.0.0.1:8000/clustering", {
        method: "POST",
        body: fd
      });

      const json = await res.json();
      this.$emit("hasil", json.data);
      this.loading = false;
    }
  }
};
</script>

<style scoped>
.card {
  max-width: 600px;
  padding: 20px;
  margin-bottom: 20px;
  border-radius: 12px;
  background: #f9fafb;
  box-shadow: 0 4px 10px rgba(0,0,0,.08);
}

input {
  display: block;
  margin: 10px 0 15px;
}

button {
  padding: 10px 16px;
  border: none;
  border-radius: 8px;
  background: #2563eb;
  color: white;
  cursor: pointer;
}

button:disabled {
  background: #9ca3af;
  cursor: not-allowed;
}
</style>
