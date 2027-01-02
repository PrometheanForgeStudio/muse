/** The web code of the studio's server side: pages move here from the app. The app shares
 * what they are drawn with, and has the translations they use. */
import Link from "next/link"
import { register } from "@workspace/plugin-sdk"
import {
  ClipboardCheckIcon,
  CpuIcon,
  FlaskConicalIcon,
  FolderTreeIcon,
  ListChecksIcon,
  PlusIcon,
} from "lucide-react"
import { useTranslation } from "react-i18next"

import { Button } from "@workspace/ui/components/button"

import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@workspace/ui/components/table"

import { StatusBadge } from "@workspace/studio-web/assets/badges"
import { FilesPage } from "@workspace/studio-web/files/files-page"
import { pageOptions } from "@workspace/studio-web/page-options"
import { Reviews } from "@workspace/studio-web/reviews/reviews"
import { Muted, PageTitle, Problem } from "@workspace/studio-web/ui"
import { RunProgress, elapsed } from "@workspace/studio-web/runs/progress"
import { currentLocale } from "@workspace/i18n"
import { runHref, useStudio } from "@workspace/studio-web/api"
import type { Run } from "@workspace/studio-web/types/runs"
import { parseServerTime } from "@workspace/app-shell/lib/time"

import QuickTasksPage from "./quick-tasks/page"
import ToolsPage from "./tools/page"

function RunsPage() {
  const { t } = useTranslation("studio")
  const { data, error } = useStudio<Run[]>("/runs?limit=200", 3000)
  return (
    <div className="flex flex-col gap-4">
      <PageTitle
        title={t("runsPage.title")}
        description={t("runsPage.description")}
      />
      <Button
        size="sm"
        className="self-start"
        render={<Link href="/runs/new/" />}
        nativeButton={false}
      >
        <PlusIcon data-icon="inline-start" /> {t("runsPage.new")}
      </Button>
      <Problem error={error} />
      {data?.length === 0 ? <Muted>{t("runsPage.empty")}</Muted> : null}
      {data?.length ? (
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>{t("runsPage.what")}</TableHead>
              <TableHead>{t("runsPage.status")}</TableHead>
              <TableHead>{t("runsPage.time")}</TableHead>
              <TableHead>{t("runsPage.created")}</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {data.map((run) => (
              <TableRow key={run.id}>
                <TableCell className="w-full max-w-0">
                  <Link
                    href={runHref(run.id)}
                    className="block truncate font-mono text-xs hover:underline"
                  >
                    {run.title}
                  </Link>
                </TableCell>
                <TableCell>
                  <div className="grid gap-1">
                    <StatusBadge status={run.status} />
                    <RunProgress run={run} />
                  </div>
                </TableCell>
                <TableCell>{elapsed(run)}</TableCell>
                <TableCell className="text-muted-foreground">
                  {parseServerTime(run.created_at).toLocaleString(
                    currentLocale()
                  )}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      ) : null}
    </div>
  )
}

function Files() {
  const { t } = useTranslation("studio")
  return (
    <FilesPage
      roots={pageOptions().files.roots}
      description={t("filesPage.description")}
    />
  )
}

function ReviewsPage() {
  return <Reviews evidence={pageOptions().reviews.evidence} />
}

register("muse", (plugin) => {
  plugin.translations(
    // The menu entry and the page header.
    {
      "en": {
        "Quick tasks": "Quick tasks",
        "Models & tools": "Models & tools",
        "Files": "Files",
        "Reviews": "Reviews",
        "Runs": "Runs"
      },
      "cs": {
        "Quick tasks": "Rychlé úlohy",
        "Models & tools": "Modely a nástroje",
        "Files": "Soubory",
        "Reviews": "Recenze",
        "Runs": "Spuštění"
      },
      "de": {
        "Quick tasks": "Schnellaufgaben",
        "Models & tools": "Modelle & Werkzeuge",
        "Files": "Dateien",
        "Reviews": "Reviews",
        "Runs": "Läufe"
      },
      "es": {
        "Quick tasks": "Tareas rápidas",
        "Models & tools": "Modelos y herramientas",
        "Files": "Archivos",
        "Reviews": "Revisiones",
        "Runs": "Ejecuciones"
      },
      "fr": {
        "Quick tasks": "Tâches rapides",
        "Models & tools": "Modèles et outils",
        "Files": "Fichiers",
        "Reviews": "Relectures",
        "Runs": "Exécutions"
      },
      "hi": {
        "Quick tasks": "त्वरित कार्य",
        "Models & tools": "मॉडल और टूल",
        "Files": "फाइलें",
        "Reviews": "रिव्यू",
        "Runs": "रन"
      },
      "id": {
        "Quick tasks": "Tugas cepat",
        "Models & tools": "Model dan Alat",
        "Files": "Berkas",
        "Reviews": "Tinjauan",
        "Runs": "Jalankan"
      },
      "it": {
        "Quick tasks": "Attività rapide",
        "Models & tools": "Modelli e strumenti",
        "Files": "File",
        "Reviews": "Recensioni",
        "Runs": "Esecuzioni"
      },
      "ja": {
        "Quick tasks": "クイックタスク",
        "Models & tools": "モデルとツール",
        "Files": "ファイル",
        "Reviews": "レビュー",
        "Runs": "実行"
      },
      "ko": {
        "Quick tasks": "빠른 작업",
        "Models & tools": "모델 및 도구",
        "Files": "파일",
        "Reviews": "리뷰",
        "Runs": "실행"
      },
      "nl": {
        "Quick tasks": "Snelle taken",
        "Models & tools": "Modellen en gereedschappen",
        "Files": "Bestanden",
        "Reviews": "Beoordelingen",
        "Runs": "Uitvoeringen"
      },
      "pl": {
        "Quick tasks": "Szybkie zadania",
        "Models & tools": "Modele i narzędzia",
        "Files": "Pliki",
        "Reviews": "Recenzje",
        "Runs": "Uruchomienia"
      },
      "pt-BR": {
        "Quick tasks": "Tarefas rápidas",
        "Models & tools": "Modelos e ferramentas",
        "Files": "Arquivos",
        "Reviews": "Avaliações",
        "Runs": "Execuções"
      },
      "pt-PT": {
        "Quick tasks": "Tarefas rápidas",
        "Models & tools": "Modelos e ferramentas",
        "Files": "Ficheiros",
        "Reviews": "Revisões",
        "Runs": "Execuções"
      },
      "ro": {
        "Quick tasks": "Sarcini rapide",
        "Models & tools": "Modele și unelte",
        "Files": "Fișiere",
        "Reviews": "Recenzii",
        "Runs": "Rulări"
      },
      "ru": {
        "Quick tasks": "Быстрые задачи",
        "Models & tools": "Модели и инструменты",
        "Files": "Файлы",
        "Reviews": "Рецензии",
        "Runs": "Запуски"
      },
      "sv": {
        "Quick tasks": "Snabbuppgifter",
        "Models & tools": "Modeller och verktyg",
        "Files": "Filer",
        "Reviews": "Granskningar",
        "Runs": "Körningar"
      },
      "tr": {
        "Quick tasks": "Hızlı görevler",
        "Models & tools": "Modeller ve Araçlar",
        "Files": "Dosyalar",
        "Reviews": "İncelemeler",
        "Runs": "Çalıştırmalar"
      },
      "uk": {
        "Quick tasks": "Швидкі завдання",
        "Models & tools": "Моделі та інструменти",
        "Files": "Файли",
        "Reviews": "Рецензії",
        "Runs": "Запуски"
      },
      "vi": {
        "Quick tasks": "Tác vụ nhanh",
        "Models & tools": "Mô hình và công cụ",
        "Files": "Tập tin",
        "Reviews": "Xem xét",
        "Runs": "Chạy"
      },
      "zh-CN": {
        "Quick tasks": "快捷任务",
        "Models & tools": "模型和工具",
        "Files": "文件",
        "Reviews": "评审",
        "Runs": "运行"
      },
      "zh-TW": {
        "Quick tasks": "快速任務",
        "Models & tools": "模型與工具",
        "Files": "檔案",
        "Reviews": "評審",
        "Runs": "執行"
      }
    }
  )
  // Entries join their group in this order.
  plugin.replace("/quick-tasks/", QuickTasksPage)
  plugin.menu({
    path: "/quick-tasks/",
    title: "Quick tasks",
    icon: FlaskConicalIcon,
    area: "assets",
    adminOnly: true,
  })
  plugin.replace("/files/", Files)
  plugin.menu({
    path: "/files/",
    title: "Files",
    icon: FolderTreeIcon,
    area: "assets",
    adminOnly: true,
  })
  plugin.replace("/reviews/", ReviewsPage)
  plugin.menu({
    path: "/reviews/",
    title: "Reviews",
    icon: ClipboardCheckIcon,
    area: "activity",
    adminOnly: true,
  })
  plugin.replace("/tools/", ToolsPage)
  plugin.menu({
    path: "/tools/",
    title: "Models & tools",
    icon: CpuIcon,
    area: "tools",
    adminOnly: true,
  })
  plugin.replace("/runs/", RunsPage)
  plugin.menu({
    path: "/runs/",
    title: "Runs",
    icon: ListChecksIcon,
    area: "activity",
    adminOnly: true,
  })
})
