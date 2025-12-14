<template>
  <div class="container">
    <h2>Sistem Clustering Kestabilan Perusahaan</h2>

    <FileUpload @hasil="data = $event" />
    <CompanyTable :data="data" />
    <DownloadButton v-if="data.length" />
  </div>
</template>

<style scoped>
.container {
  max-width: 900px;
  margin: 40px auto;
  font-family: Arial, sans-serif;
}
</style>

<script>
import FileUpload from "./components/FileUpload.vue";
import CompanyTable from "./components/CompanyTable.vue";
import DownloadButton from "./components/DownloadButton.vue";

export default {
  components: { FileUpload, CompanyTable, DownloadButton },
  data() {
    return { data: [] };
  }
};
</script>
